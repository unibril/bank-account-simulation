from db import get_connection

def transactions(sender_id):
    conn = get_connection()
    cursor = conn.cursor()
    what = input("To you want to transfer money? ").lower().strip()
    if what == "yes":
        amt = float(input("How much do you want to send? "))
        cursor.execute("SELECT balance FROM accounts WHERE account_id = %s", (sender_id,))
        result = cursor.fetchone()
        balance= result[0]
        print("Your balance is ", balance)
        if amt>balance:
            raise Insufficientfundserror("Not enough balance")
        elif amt <= result[0]:
            receiver_id = int(input("Enter the id to whom you want to send "))
            conf = input("Sure? ").lower().strip()
            try:
                if conf == 'yes':
                    cursor.execute("UPDATE accounts SET balance = balance - %s WHERE account_id = %s", (amt, sender_id))
                    cursor.execute("UPDATE accounts SET balance = balance + %s WHERE account_id = %s", (amt, receiver_id))
                    cursor.execute("""
                    INSERT INTO transactions (account_id, type, amount, description)
                    VALUES (%s, %s, %s, %s)
                    """, (sender_id, 'transfer_out', amt, f"Transferred {amt} NPR to account {receiver_id}"))
                    cursor.execute("""
                    INSERT INTO transactions (account_id, type, amount, description)
                    VALUES (%s, %s, %s, %s)
                    """, (receiver_id, 'transfer_out', amt, f"Received {amt} NPR to from {sender_id}"))
                    conn.commit()
            except Exception as e:
                    conn.rollback()
                    raise


    
