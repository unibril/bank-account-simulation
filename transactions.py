from db import get_connection
class InsufficientFundsError(Exception):
    pass
def transactions(sender_id):
    conn = get_connection()
    cursor = conn.cursor()
    what = input("To you want to transfer money? ").lower().strip()
    try:
        if what == "yes":
            while True:
                amt = float(input("How much do you want to send? "))
                cursor.execute("SELECT balance FROM accounts WHERE account_id = %s", (sender_id,))
                result = cursor.fetchone()
                balance= result[0]
                print("Your balance is ", balance)
                if amt>balance:
                    print("Not enough balance.")
                else:
                    receiver_id = int(input("Enter the id to whom you want to send "))
                    conf = input("Sure? ").lower().strip()
                    cursor.execute("SELECT balance FROM accounts WHERE account_id = %s", (receiver_id,))
                    receiver = cursor.fetchone()
                    if not receiver:
                        print("Receiver account not found.")
                        continue
                    try:
                        if conf == 'yes':
                            print("GOing vrom")
                            cursor.execute("UPDATE accounts SET balance = balance - %s WHERE account_id = %s", (amt, sender_id))
                            cursor.execute("UPDATE accounts SET balance = balance + %s WHERE account_id = %s", (amt, receiver_id))
                            cursor.execute("""
                            INSERT INTO transactions (account_id, type, amount, description)
                            VALUES (%s, %s, %s, %s)
                            """, (sender_id, 'transfer_out', amt, f"Transferred {amt} NPR to account {receiver_id}"))
                            cursor.execute("""
                            INSERT INTO transactions (account_id, type, amount, description)
                            VALUES (%s, %s, %s, %s)
                            """, (receiver_id, 'transfer_in', amt, f"Received {amt} NPR to from {sender_id}"))
                            conn.commit()
                        else:
                            print("Meh you suck")
                    except Exception as e:
                            conn.rollback()
                            raise
                huh = input("continue?")
                if huh.lower().strip() == 'no':
                    break
        else:
            print("OK")
        print("Thanks for using the best expressto send money ")
    finally:
        cursor.close()
        conn.close()
                        

            
