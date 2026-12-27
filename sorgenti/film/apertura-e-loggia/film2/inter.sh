# da 12 a 24 pose al secondo, scena per scena, così gli stacchi restano netti
cd /home/user/film2; k(){ q=$1;a=$2;n=$3;o=$4;N=$5; rm -rf i$q; mkdir i$q; ffmpeg -v error -y -framerate 12 -start_number $a -i f12/%05d.jpg -frames:v $n -an -c:v ffv1 i$q/a.mkv; ffmpeg -v error -y -i i$q/a.mkv -vf "tpad=stop_mode=clone:stop=3,minterpolate=fps=24:mi_mode=mci:mc_mode=aobmc:me_mode=bidir:vsbmc=1:scd=none" -frames:v $N -start_number $o -q:v 2 i$q/%05d.jpg; ls i$q | wc -l; }
k 0 0 72 0 144 & k 1 72 56 144 111 & k 2 128 86 255 173 & k 3 214 72 428 143 & wait
