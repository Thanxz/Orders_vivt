own = int(input("Own order 0/1: "))
sent = int(input("Sent 0/1: "))
done = int(input("Cancelled 0/1: "))
paid = int(input("Paid 0/1: "))
if own == 0:
    result = "DENIED_OWNER"
else:
    if sent == 1:
        result = "DENIED_SENT"
    else:
        if done == 1:
            result = "UNCHANGED"
        else:
            if paid == 1:
                result = "CANCEL_REFUND"
            else:
                result = "CANCEL"
print(result)
