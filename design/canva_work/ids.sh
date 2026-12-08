# usage: ids.sh spec.json "ID1 ID2 ..."
python3 -c "
import json,sys;p=json.load(open('$1'))['page']+'-'
json.dump([p+i for i in '$2'.split()],open('/tmp/ids.json','w'))"
python3 place.py "$1" 2 /tmp/ids.json
