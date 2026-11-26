from pymysql import *
import doctor
import patient
import appointment
def admininfo():
    try:
        username=input("Enter the user name:")
        password=input("Enter the password:")
        con=connect(host="localhost",user="root",password="malar@2005",database="hospitaldb")
        q=f"select * from admin where username='{username}' and password='{password}'"
        cur=con.cursor()
        cur.execute(q)
        result=cur.fetchall()
        count=0  
        for i in result:
            count+=1
        if(count==1):
            print("Login success...")
            while(True):
                print("Hospital Management System")
                ch=int(input("1.Doctror\n2.Patient\n3.Appointment\n4.exit\nselect any 1:"))
                if(ch==1):
                    doctor.doc.doctormenu()
                elif(ch==2):
                    patient.pat.patientmenu()
                elif(ch==3):
                    appointment.app.appointmentmenu()
                elif(ch==4):
                    print("Exiting")
                    break
                else:
                    print("invalid choice...")
        else:
            print("Invalid...")
        con.close()
    except Exception as e:
        print(e)

def patientinfo():
    try:
        patient_id=int(input("Enter the Patient id:"))
        patient_name=input("Enter the Patient Name:")
        email=input("Enter the E-mail:")
        phno=int(input("Enter the phone number:"))
        password=input("Enter the password:")
        con=connect(host="localhost",user="root",password="malar@2005",database="hospitaldb")
        q=f"insert into patientreg (patient_id,patient_name,email,phno,password) values(%s,%s,%s,%s,%s)"
        cur=con.cursor()
        cur.execute(q,(patient_id,patient_name,email,phno,password))
        con.commit()
        cur.close()
        con.close()
        print("patient register successfully...")
    except Exception as e:
        print(e)

def patientlogin():
    try:
        patient_id=int(input("Enter the id:"))
        patient_name=input("Enter the name:")
        password=input("Enter the password:")
        con=connect(host="localhost",user="root",password="malar@2005",database="hospitaldb")
        q=f"select * from patientreg where patient_id=%s and password=%s and patient_name=%s"
        cur=con.cursor()
        cur.execute(q,(patient_id,password,patient_name))
        result=cur.fetchone()
        if result:
            print("Login success...")
            patientmenu(patient_id)
        else:
            print("Invalid login...")
        cur.close()
        con.close()
    except Exception as e:
            print(e)
def patientmenu(patient_id):
    while(True):
        print("Hospital Management System")
        ch=int(input("1.Doctror\n2.Patient\n3.Appointment\n4.exit\nselect any 1:"))
        if(ch==1):
            doctor.doc.viewinfo()
        elif(ch==2):
            patient.pat.findinfo()
        elif(ch==3):
            appointment.app.findinfo()
        elif(ch==4):
            print("Exiting")
            break
        else:
            print("invalid choice...")
print("Hospital Management System")
while(True):
    choice=int(input("1.admin\n2.patient register\n3.patient login\nselect any one:"))
    if(choice==1):
        admininfo()
    elif(choice==2):
        patientinfo()
    elif(choice==3):
        patientlogin()
    else:
        print("invalid choice...")