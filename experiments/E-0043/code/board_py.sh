#!/bin/bash
# Run a local python file on the Pi through ssh stdin (nothing is written there). Usage: board_py.sh FILE.py
P=/NAS/SJ/POSTECH/dl_imp/project; . $P/pi.env; KEY=$(eval echo $PI_KEY)
ssh -o BatchMode=yes -o ControlMaster=no -o ControlPath=none -i $KEY -p $PI_PORT $PI_USER@$PI_HOST '~/hailo-venv/bin/python -I -' < $1 2>&1 | sed -e "s/$PI_HOST/<host>/g" -e "s#/home/$PI_USER#~#g" -e "s/$PI_USER/<user>/g"
