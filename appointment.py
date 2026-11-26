from pymysql import *
class aptminfo():
    def addinfo(self):
        try:
            app_id=int(input("Enter the Appointment id:"))
            patient_id=int(input("Enter the Patient id:"))
            doctor_id=int(input("Enter the Doctor id:"))
            app_time=input("Enter the Appointment Time:")
            app_date=input("Enter the Appointment Date:")
            reason=input("Enter the Reason:")
            status=input("Enter the Status:")
            treatment_id=int(input("Enter the Treatment id:"))
            treatment_name=input("Enter the Treatment name:")
            cost=float(input("Enter the cost:"))
            available=input("Enter the availability:")
            description=input("Enter the Description:")
            payment_id=int(input("Enter the Payment id:"))
            payment_date=input("Enter the Payment Date:")
            method=input("Enter the Method:")
            amount=float(input("Enter the Amount:"))
            con=connect(host="localhost",user="root",password="malar@2005",database="hospitaldb")
            q=f"insert into appointment values({app_id},{patient_id},{doctor_id},'{app_time}','{app_date}','{reason}','{status}',{treatment_id},'{treatment_name}',{cost},'{available}','{description}',{payment_id},'{payment_date}','{method}',{amount})"
            cur=con.cursor()
            r=cur.execute(q)
            con.commit()
            print("Appointment information inserted successfully...")
            con.close()
        except Exception as e:
            print(e)
    def updateinfo(self):
        try:
            app_id=int(input("Enter the Appointment id:"))
            patient_id=int(input("Enter the Patient id:"))
            doctor_id=int(input("Enter the Doctor id:"))
            app_time=input("Enter the Appointment time:")
            app_date=input("Enter the Appointment date:")
            cost=float(input("Enter the cost:"))
            amount=float(input("Enter the Amount:"))
            con=connect(host="localhost",user="root",password="malar@2005",database="hospitaldb")
            q=f"update appointment set patient_id={patient_id}, doctor_id={doctor_id},app_time='{app_time}',app_date='{app_date}',cost={cost},amount={amount} where app_id={app_id}"
            cur=con.cursor()
            r=cur.execute(q)
            con.commit()
            print("Appointment information updated successfully...")
            con.close()
        except Exception as e:
            print(e)
    def deleteinfo(self):
            try:
                app_id=int(input("Enter the Appointment id:"))
                con=connect(host="localhost",user="root",password="malar@2005",database="hospitaldb")
                q=f"delete from appointment where app_id={app_id}"
                cur=con.cursor()
                r=cur.execute(q)
                con.commit()
                print("Appointment information deleted successfully...")
                con.close()
            except Exception as e:
                print(e)
    def findinfo(self):
            try:
                patient_id=int(input("Enter the id:"))
                con=connect(host="localhost",user="root",password="malar@2005",database="hospitaldb")
                q=f"select * from appointment where patient_id={patient_id}"
                cur=con.cursor()
                cur.execute(q)
                result=cur.fetchall()
                count=0
                print("Appointment id\tPatient id\tDoctor id\tAppointment time\tAppointment date\tReason\tStatus\tTreatment id\tTreatment name\tCost\tAvailable\tDescription\tPayment_id\tPayment_date\tMethod\tAmount")
                for i in result:
                    for j in i:
                        print(j,end="\t")
                    print()
                    count+=1
                if(count==0):
                    print("Invalid id...")
                con.close()
            except Exception as e:
                print(e)
    def viewinfo(self):
            try:
                con=connect(host="localhost",user="root",password="malar@2005",database="hospitaldb")
                q=f"select * from appointment"
                cur=con.cursor()
                cur.execute(q)
                result=cur.fetchall()
                count=0
                print("Appointment id\tPatient id\tDoctor id\tAppointment time\tAppointment date\tReason\tStatus\tTreatment id\tTreatment name\tCost\tAvailable\tDescription\tPayment_id\tPayment_date\tMethod\tAmount")
                for i in result:
                    for j in i:
                        print(j,end="\t\t")
                    print()
                    count+=1
                if(count==0):
                    print("Table is empty")
                con.close()
            except Exception as e:
                print(e)
    def appointmentmenu(self):
        while(True):
            choice=int(input("1.add Appointment\n2.update Appointment\n3.delete Appointment\n4.view Appointment\n5.exit\nselect any 1:"))
            if(choice==1):
                app.addinfo() 
            elif(choice==2):
                app.updateinfo()
            elif(choice==3):
                app.deleteinfo()
            elif(choice==4):
                app.viewinfo()
            else:
                print("Exiting...")
                break
app=aptminfo() 
                     
