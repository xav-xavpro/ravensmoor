import json,sys,subprocess
# usage: stage1.py spec title bgmedia alt "old ids"
spec,title,bg,alt,old=sys.argv[1:6]
ops=[{"type":"update_title","title":title},{"type":"update_fill","locator_id":"PBPm9FXpqZzn8wRW-LBn3CcdrRwk6PdVX","asset_type":"image","asset_id":bg,"alt_text":alt}]
ops+=[{"type":"delete_element","locator_id":"PBPm9FXpqZzn8wRW-"+i} for i in old.split()]
ops+=json.loads(subprocess.check_output(["python3","place.py",spec,"1"]))
print(json.dumps(ops,ensure_ascii=False,separators=(',',':')))
