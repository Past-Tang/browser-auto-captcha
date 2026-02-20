import poplib


def GetMails():
    server = poplib.POP3('imap.163.com')
    server.user('pastwill@163.com')
    server.pass_('HVBRGKMMWCRWKVOR')
    resp, mails, octets = server.list()
    index = len(mails)
    _, lines, _ = server.retr(index)
    server.quit()
    return lines[-2].decode('utf-8')
