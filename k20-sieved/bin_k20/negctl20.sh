#!/bin/sh
# gate/bin/negctl20.sh (agent GR7): positive checks + negative controls for gate/k20/sieved (hull without 3-adic row). Run from gate/.
D=k20/sieved; F=$D/f; A=385543859986; S=440301256704; H=$F/hull_k20.tsv; T=$(mktemp -d)
echo "== positive"
python3 bin/chk_sieved0.py $H $F/leaves_sieved.txt $F/off.tsv $D/M/wit.txt
echo "== neg1: one chain leaf moved into off.tsv (must FAIL: off leaf meets hull)"
head -1 $F/leaves_sieved.txt > $T/mv; tail -n +2 $F/leaves_sieved.txt > $T/l1; cat $F/off.tsv $T/mv > $T/o1
python3 bin/chk_sieved0.py $H $T/l1 $T/o1; echo "rc $?"
echo "== neg2: one off leaf dropped (must FAIL: Kraft)"
grep -v '^#' $F/off.tsv | tail -n +2 > $T/o2; python3 bin/chk_sieved0.py $H $F/leaves_sieved.txt $T/o2; echo "rc $?"
echo "== neg3: one chain leaf dropped (must FAIL: Kraft)"
tail -n +2 $F/leaves_sieved.txt > $T/l3; python3 bin/chk_sieved0.py $H $T/l3 $F/off.tsv; echo "rc $?"
echo "== neg4: one child half of an off leaf added (must FAIL: overlap)"
grep -v '^#' $F/off.tsv | head -1 | awk '{print $1+0, $2+1}' > $T/x; cat $F/off.tsv $T/x > $T/o4; python3 bin/chk_sieved0.py $H $F/leaves_sieved.txt $T/o4; echo "rc $?"
echo "== neg5: hull with a 3-adic row (must FAIL: wrong checker)"
cp $H $T/h5; printf 'three\t0\t27\t0\tfake\n' >> $T/h5; python3 bin/chk_sieved0.py $T/h5 $F/leaves_sieved.txt $F/off.tsv; echo "rc $?"
echo "== neg6: one hop corrupted (u -> u+1) in the first ~2000 lines (whole blocks) of the wit (must FAIL)"
awk 'NR>2000 && $1=="L"{exit} {print}' $D/M/wit.txt > $T/w0; awk 'BEGIN{d=0} $1=="C" && !d {$2=$2+1; d=1} {print}' $T/w0 > $T/w
python3 bin/verify.py $D/fin/labels.txt $T/w > $T/v 2>&1; echo "rc $? $(tail -1 $T/v | cut -c1-60)"
python3 bin/verify.py $D/fin/labels.txt $T/w0 2>&1 | tail -1
echo "== neg7: one used helper X -> X+2304 (must report 1 failure)"
awk -F'\t' 'BEGIN{OFS="\t"} NR==2{$1=$1+2304} {print}' $D/fin/used_helpers.tsv > $T/u; python3 bin/recheck.py $T/u $A $S; echo "rc $?"
echo "== neg8: helpers re-priced against the k21 buyer (wrong ray; must report failures)"
python3 bin/recheck.py $D/fin/used_helpers.tsv 165393231634 880602513408; echo "rc $?"
rm -rf $T
