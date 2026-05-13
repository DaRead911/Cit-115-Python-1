#David Read
#Python Coding Assighnment
#Final Project
#I liked thinking about this project more then the rest
#I struggled with getting it to test right i missed small errors that coulve benn better if i slowed down
#This semester i learned pretty how to make a code from scratch its not easy and takes a while but its defiently fun
 
def PromptForInput(sMessageDR):
    while True:
        try:

            fAmountDR = float(input(sMessageDR))
            if fAmountDR > 0:
                return fAmountDR
            
            else:
                print("Enter a number that is > 0")
                
        except ValueError:
            print("Enter a number that is > 0")
    
def Deposit(fBalanceDR, lstHistoryDR):
    
    fDepositDR = PromptForInput("Enter deposit amount:")
                                
    fBalanceDR = fBalanceDR + fDepositDR
                                
    lstHistoryDR.append(["Deposited", fDepositDR])
                                
    print("Deposit successful! New balance: $", format(fBalanceDR,",.2F"))

    return fBalanceDR

def Withdraw(fBalanceDR, lstHistoryDR):
    
    fWithdrawDR = PromptForInput("Enter withdraw amount: ")

    if  fWithdrawDR > fBalanceDR:
        
         print("Insufficient funds")

    else:

        fBalanceDR = fBalanceDR - fWithdrawDR

        lstHistoryDR.append(["Withdraw", fWithdrawDR])

        print("Withdraw successful! New balance: $", format(fBalanceDR, ",.2f"))

    return fBalanceDR

def CheckBalance(fBalanceDR):

     print("Your current balance is: $", format(fBalanceDR, ",.2f"))
     

def TransactionHistory(lstHistoryDR):
     print("Transaction History:")
     
     print("+--------------------------------------+")
     
     for lstItemDR in lstHistoryDR:

         print ("|",lstItemDR[0],": $", format(lstItemDR[1],".2f"))
         
     print("+---------------------------------------+")

def InterestApplication(fBalanceDR, lstHistoryDR):
    if fBalanceDR == 0:
        
       print("Balance is 0 and no interest will be calculated.")

       
    else:

        fRateDR = PromptForInput("Enter interest rate: ")

        fInterestDR = fBalanceDR * (fRateDR / 100 / 12)

        fBalanceDR = fBalanceDR + fInterestDR

        lstHistoryDR.append(["Interest", fInterestDR])
                                 
        print("Interest applied: $", format(fBalanceDR, ",.2f"),
              "New balance: $", format(fBalanceDR,",.2f"))
    return fBalanceDR

def ProduceStatement(lstHistoryDR):
     objFileDR = open("DRBankStatements.txt","w")
     
     if len(lstHistoryDR) == 0:
         
         objFileDR.write("No transactions.\n")
     else:

          for lstItemDR in lstHistoryDR:

              objFileDR.write(lstItemDR[0] + " $"
                              + format(lstItem[1], ",.2f") + "\n")

              
     objFileDR.close()

def main():
     fBalanceDR = 0.0
     lstHistoryDR = []

     print("Welcome to David's Python Banking System")

     iChoiceDR =0

     while iChoiceDR != 6:
         print("1. Deposit Money")
         print("2. Withdraw Money")
         print("3. Check Balance")
         print("4. View Transaction History")
         print("5. Calculate and Apply Interest")
         print("6. Exit")

         try:
             iChoiceDR = int(input("Choose an option (1-6): "))

             if iChoiceDR == 1:
                 fBalanceDR = Deposit(fBalanceDR, lstHistoryDR)
                 
             elif iChoiceDR == 2:
                 fBalanceDR = Withdraw(fBalanceDR, lstHistoryDR)
                 
             elif iChoiceDR == 3:
                 CheckBalance(fBalanceDR)
                 
             elif iChoiceDR == 4:
                 TransactionHistory(lstHistoryDR)
                 
             elif iChoiceDR == 5:
                 fBalanceDR = InterestApplication(fBalanceDR, lstHistoryDR)
                 
             elif iChoiceDR == 6:
                 ProduceStatement(lstHistoryDR)
                 print("Thank you for using the bank system.")
                 
             else:
                 print("Please choose 1 through 6.")

         except ValueError:
             print("Please enter a valid number.")
main()
 
