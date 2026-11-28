# Hailo-8L int8 emulator as an NPU server (Q-Pi10 board-sim gap probe, 2026-11-27). Speaks vla_gate/npu_client.py's protocol:
# the client sends one 224x224x3 uint8 frame, the server returns the encoder's (7,7,64) float32 output as computed by the DFC's
# quantized emulator (InferenceContext.SDK_QUANTIZED) of the same quantized HAR the board's HEF was compiled from.
#   CUDA_VISIBLE_DEVICES=k /SSD/hailo_dfc_env/bin/python hailo_emu_server.py PORT [/SSD/dl_imp_vla/dfc2/x4dn3_q.har] [native]
import sys,socket,socketserver,threading,numpy as np
from hailo_sdk_client import ClientRunner,InferenceContext
PORT=int(sys.argv[1]); HAR=sys.argv[2] if len(sys.argv)>2 else '/SSD/dl_imp_vla/dfc2/x4dn3_q.har'
CTX=InferenceContext.SDK_NATIVE if len(sys.argv)>3 and sys.argv[3]=='native' else InferenceContext.SDK_QUANTIZED
r=ClientRunner(har=HAR); L=threading.Lock(); N=224*224*3
# the emulator as one persistent Keras model (runner.infer rebuilds its graph per call: ~19 s per frame)
cm=r.infer_context(CTX); cx=cm.__enter__(); KM=r.get_keras_model(cx); import tensorflow as tf
_z=np.zeros((1,224,224,3),np.float32); KM.build(tf.data.Dataset.from_tensor_slices((_z,_z)).batch(1))
@tf.function(reduce_retracing=True)
def _f(x): return KM(x,training=False)
def emb(x):
    with L: return np.array(_f(tf.constant(x[None].astype(np.float32)))).reshape(-1).astype(np.float32)
emb(np.zeros((224,224,3),np.uint8))
class H(socketserver.BaseRequestHandler):
    def handle(s):
        s.request.setsockopt(socket.IPPROTO_TCP,socket.TCP_NODELAY,1)
        while True:
            b=bytearray()
            while len(b)<N:
                c=s.request.recv(N-len(b))
                if not c: return
                b+=c
            s.request.sendall(emb(np.frombuffer(bytes(b),np.uint8).reshape(224,224,3)).tobytes())
class T(socketserver.ThreadingMixIn,socketserver.TCPServer): allow_reuse_address=True; daemon_threads=True
print('ready',flush=True); T(('127.0.0.1',PORT),H).serve_forever()
