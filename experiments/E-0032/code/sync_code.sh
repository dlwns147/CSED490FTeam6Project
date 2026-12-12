#!/bin/bash
# copies experiments/E-0032/code to gs09 work dir (inside container path /SSD/dl_imp_vla/work/E-0032/code)
cd /login2-data/leesangjun/SJ/POSTECH/dl_imp/project/experiments/E-0032 && tar cf - code | ssh gs02-gs09 "docker exec -i dlimp tar xf - -C /SSD/dl_imp_vla/work/E-0032"
