from practices.session_log import SessionLog


log = SessionLog()
log.append("note", "café")
log.redact(0, 3, 1, "e")
log.get(0)["body"] # "café"

log = SessionLog()
log.append("note" "a\nb")
log.dump() # 