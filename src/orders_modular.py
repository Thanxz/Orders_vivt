def cancel_action(done, paid):
    if done == 1:
        return "UNCHANGED"
    else:
        if paid == 1:
            return "CANCEL_REFUND"
        else:
            return "CANCEL"


def check_sent(sent, done, paid):
    if sent == 1:
        return "DENIED_SENT"
    else:
        return cancel_action(done, paid)


def resolve(own, sent, done, paid):
    if own == 0:
        return "DENIED_OWNER"
    else:
        return check_sent(sent, done, paid)


own = int(input("Own order 0/1: "))
sent = int(input("Sent 0/1: "))
done = int(input("Cancelled 0/1: "))
paid = int(input("Paid 0/1: "))
result = resolve(own, sent, done, paid)
print(result)
