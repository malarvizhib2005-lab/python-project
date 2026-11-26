from pymysql import *
class docinfo():
    def addinfo(self):
        try:
            doctor_id=int(input("Enter the doctor id:"))
            doctor_name=input("Enter the doctor name:")
            specialization=input("Enter the specialization:")
            staff_id=int(input("Enter the staff id:"))
            name=input("Enter the staff name:")
            phno=int(input("Enter the phone number:"))
            role=input("Enter the role:")
            salary=float(input("Enter the salary:"))
            available=input("Enter the availability:")
            con=connect(host="localhost",user="root",password="malar@2005",database="hospitaldb")
            q=f"insert into doctorinfo values({doctor_id},'{doctor_name}','{specialization}',{staff_id},'{name}',{phno},'{role}',{salary},'{available}')"
            cur=con.cursor()
            r=cur.execute(q)
            con.commit()
            print("Doctor information inserted successfully...")
            con.close()
        except Exception as e:
            print(e)
    def updateinfo(self):
        try:
            doctor_id=int(input("Enter the doctor id:"))
            doctor_name=input("Enter the doctor name:")
            specialization=input("Enter the specialization:")
            available=input("Enter the availability:")
            con=connect(host="localhost",user="root",password="malar@2005",database="hospitaldb")
            q=f"update doctorinfo set doctor_name='{doctor_name}', specialization='{specialization}',available='{available}' where doctor_id={doctor_id}"
            cur=con.cursor()
            r=cur.execute(q)
            con.commit()
            print("Doctor information updated successfully...")
            con.close()
        except Exception as e:
            print(e)
    def deleteinfo(self):
            try:
                doctor_name=input("Enter the doctor name:")
                con=connect(host="localhost",user="root",password="malar@2005",database="hospitaldb")
                q=f"delete from doctorinfo where doctor_name='{doctor_name}'"
                cur=con.cursor()
                r=cur.execute(q)
                con.commit()
                print("Doctor information deleted successfully...")
                con.close()
            except Exception as e:
                print(e)
    def viewinfo(self):
            try:
                con=connect(host="localhost",user="root",password="malar@2005",database="hospitaldb")
                q=f"select * from doctorinfo"
                cur=con.cursor()
                cur.execute(q)
                result=cur.fetchall()
                count=0
                print("Doctor_id\tDoctor_name\tspecialization\tStaff_id\tName\tPhno\tRole\tSalary\tAvailable")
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
    def doctormenu(self):
        while(True):
            choice=int(input("1.add doctor\n2.update doctor\n3.delete doctor\n4.view doctor\n5.exit\nselect any 1:"))
            if(choice==1):
                doc.addinfo() 
            elif(choice==2):
                doc.updateinfo()
            elif(choice==3):
                doc.deleteinfo()
            elif(choice==4):
                doc.viewinfo()
            else:
                print("Exiting...")
                break
doc=docinfo() 
                     
