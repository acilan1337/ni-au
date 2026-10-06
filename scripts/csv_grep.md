# INCAR parameters that change 
grep -E "^ +(ISMEAR|ISIF|IBRION) +=" OUTCAR | awk '{gsub(";","",$3); print $1, $3}'

# grep for k points 


# grep for OUTCAR, please note in magnetization compare OUTCAR "number of electrons" line
grep "FORCES: max atom" OUTCAR | tail -1
grep "external pressure" OUTCAR | tail -1
grep -E "free +energy +TOTEN" OUTCAR | tail -1
grep "volume of cell" OUTCAR | tail -1
grep mag OSZICAR | tail -1
awk '/magnetization \(x\)/ {f=1}
     f && /^ *[0-9]+ / {last=$0}
     f && /^tot[ \t]/  {tot=$0; f=0}
     END {print last; print tot}' OUTCAR
