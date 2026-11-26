from pymysql import *
class patinfo():
    def addinfo(self):
        try:
            patient_id=int(input("Enter the patient id:"))
            patient_name=input("Enter the patient name:")
            gender=input("Enter the gender:")
            age=int(input("Enter the age:"))
            phno=int(input("Enter the phone number:"))
            address=input("Enter the address:")
            disease=input("Enter the disease:")
            admission_date=input("Enter the admission date:")
            discharge_date=input("Enter the discharge date:")
            payment=input("Payment paid or not:")
            con=connect(host="localhost",user="root",password="malar@2005",database="hospitaldb")
            q=f"insert into patientinfo values({patient_id},'{patient_name}','{gender}',{age},{phno},'{address}','{disease}','{admission_date}','{discharge_date}','{payment}')"
            cur=con.cursor()
            r=cur.execute(q)
            con.commit()
            print("Patient information inserted successfully...")
            con.close()
        except Exception as e:
            print(e)
    def updateinfo(self):
        try:
            patient_id=int(input("Enter the patient id:"))
            patient_name=input("Enter the patient name:")
            disease=input("Enter the disease:")
            con=connect(host="localhost",user="root",password="malar@2005",database="hospitaldb")
            q=f"update patientinfo set patient_name='{patient_name}', disease='{disease}' where patient_id={patient_id}"
            cur=con.cursor()
            r=cur.execute(q)
            con.commit()
            print("Patient information updated successfully...")
            con.close()
        except Exception as e:
            print(e)
    def deleteinfo(self):
            try:
                patient_name=input("Enter the patient name:")
                con=connect(host="localhost",user="root",password="malar@2005",database="hospitaldb")
                q=f"delete from patientinfo where patient_name='{patient_name}'"
                cur=con.cursor()
                r=cur.execute(q)
                con.commit()
                print("patient information deleted successfully...")
                con.close()
            except Exception as e:
                print(e)
    def viewinfo(self):
            try:
                con=connect(host="localhost",user="root",password="malar@2005",database="hospitaldb")
                q=f"select * from patientinfo"
                cur=con.cursor()
                cur.execute(q)
                result=cur.fetchall()
                count=0
                print("Patient_id\tPatient_name\tAge\tPhno\tAddress\tDisease\tAdmission date\tDischarge date\tPayment")
                for i in result:
                    for j in i:
                        print(j,end="\t")
                    print()
                    count+=1
                if(count==0):
                    print("Table is empty")
                con.close()
            except Exception as e:
                print(e)
    def findinfo(self):
            try:
                patient_id=int(input("Enter the id:"))
                con=connect(host="localhost",user="root",password="malar@2005",database="hospitaldb")
                q=f"select * from patientinfo where patient_id={patient_id}"
                cur=con.cursor()
                cur.execute(q)
                result=cur.fetchall()
                count=0
                print("Patient_id\tPatient_name\tAge\tPhno\tAddress\tDisease\tAdmission date\tDischarge date\tPayment")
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
            

    def patientmenu(self):
        while (True):
            choice=int(input("1.add patient\n2.update patient\n3.delete patient\n4.view patient\n5.exit\nselect any 1:"))
            if(choice==1):
                pat.addinfo() 
            elif(choice==2):
                pat.updateinfo()
            elif(choice==3):
                pat.deleteinfo()
            elif(choice==4):
                pat.viewinfo()
            else:
                print("Exiting...")
                break
pat=patinfo() 
 
