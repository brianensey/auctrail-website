from aiosmtpd.controller import Controller
from aiosmtpd.smtp import AuthResult
import email,time,json
from email import policy
class H:
    async def handle_DATA(s,srv,ses,env):
        m=email.message_from_bytes(env.content,policy=policy.default)
        open('/home/claude/media/mail.jsonl','a').write(json.dumps({'to':env.rcpt_tos,'subject':str(m['subject']),'text':m.get_body(('plain',)).get_content(),'html':m.get_body(('html',)).get_content()})+"\n")
        return '250 OK'
Controller(H(),hostname='127.0.0.1',port=2525,auth_require_tls=False,authenticator=lambda *a:AuthResult(success=True)).start()
while 1: time.sleep(9)
