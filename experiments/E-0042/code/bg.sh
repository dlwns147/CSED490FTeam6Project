#!/bin/bash
# Start a command detached from this session (setsid nohup). Log $LOG; at exit $LOG minus .log + .end gets "EXIT rc time". Usage: LOG=/path/x.log bg.sh CMD...
export LOG; rm -f "${LOG%.log}.end"
setsid nohup bash -c '"$@" > "$LOG" 2>&1; echo "EXIT $? $(date +%s)" > "${LOG%.log}.end"' _ "$@" > /dev/null 2>&1 < /dev/null &
