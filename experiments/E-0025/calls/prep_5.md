# prep_5 (2026-12-12)
Changed `code/launch.sh` only: the `rsync ... gs02-gs09:/SSD/sj_dl_imp/dl_imp_vla/rt/` (mkstemp permission denied) is now
`tar cf - -C $E/code g380.sh g380.jobs | ssh gs02-gs09 'docker exec -i dlimp tar xf - -C /SSD/dl_imp_vla/rt/'`;
the g380 existence guard now runs through `docker exec dlimp test ... /SSD/dl_imp_vla/rt/g380(.done)`; the unused `R=` line is removed.
The --reset-seed guard (host read of /NAS checkout) is unchanged and passes.
Verified: `bash -n` ok; both guard lines run alone and pass (no g380 yet). Nothing launched, tar not run.
New code hash: f2fc78db8c7073cea1e7a2818b81d860a68367d235b365f22e364c899e611e66
