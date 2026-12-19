#!/bin/bash
# E-0059 p5: run a command on the Pi through the existing access file (pi.env); never prints the address. usage: p5_pi.sh 'remote command'
. /NAS/SJ/POSTECH/dl_imp/project/pi.env 2>/dev/null || . /login2-data/leesangjun/SJ/POSTECH/dl_imp/project/pi.env
ssh -o BatchMode=yes -o ConnectTimeout=15 -i $PI_KEY -p $PI_PORT $PI_USER@$PI_HOST "$1" < /dev/null
