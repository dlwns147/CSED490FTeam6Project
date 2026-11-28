#!/bin/bash
# Pi side: SoC power (sum of current x voltage over PMIC rails) every 0.5 s for $1 seconds -> stdout "unix_time watts"
end=$(( $(date +%s) + $1 ))
while [ $(date +%s) -lt $end ]; do
  vcgencmd pmic_read_adc | awk -v t=$(date +%s.%N) '/current/{split($2,a,"=");gsub("A","",a[2]);n=$1;sub("_A$","",n);I[n]=a[2]} /volt/{split($2,a,"=");gsub("V","",a[2]);n=$1;sub("_V$","",n);V[n]=a[2]} END{s=0;for(k in I) if(k in V) s+=I[k]*V[k]; print t, s}'
  sleep 0.5
done
