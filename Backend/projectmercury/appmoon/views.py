from django.shortcuts import render
from.models import *

# Create your views here.
def index(request):
    return render(request,'index.html')

def department(request):
    data=dept_tbl.objects.all()
    return render(request,'department.html',{'data':data})



def register(request):
    if request.method=="POST":
        name=request.POST.get("name")
        mob=request.POST.get("mob")
        email=request.POST.get("email")
        password=request.POST.get("password")
        usertype=request.POST.get("usertype")
        obj=reg_tbl.objects.create(name=name,mob=mob,email=email,password=password,usertype=usertype)
        obj.save()
        if obj:
            msg="added sucess"
            return render(request,"register.html",{'msg1': msg})
        else:
            return render(request,"register.html")
    return render(request,"register.html") 
        


def login_view(request):
    if request.method=='POST':
        email=request.POST.get('email')
        password=request.POST.get('password')
        obj=reg_tbl.objects.filter(email=email,password=password)
        if obj.exists():
            for i in obj:
                idno=i.id
                user_name=i.name
                user_mobile=i.mob
                user_email=i.email
                user=i.usertype
            request.session['id1']=idno
            request.session['name']=user_name
            request.session['mobile']= user_mobile
            request.session['user_type']= user
            request.session['email']= user_email
            request.session['password']= password

            if user == 'admin':
                    return render(request,'admin.html')
            else:
                    return render(request,'customer.html')
    return render(request,'login.html')



def doctor(request):
    data=Doctor_tbl.objects.all()
    return render(request,'doctor.html',{'data':data})


def bookdata(request):
    if request.method=='POST':
        name=request.POST.get('name')
        email=request.POST.get('email')
        mobile=request.POST.get('mob')
        gender=request.POST.get('gender')
        district=request.POST.get('district')
        date=request.POST.get('date')
        test=request.POST.getlist('test')
        doctor_name=request.POST.get('doctorname')
        user_id= request.session.get('id1')
        user = reg_tbl.objects.get(id=user_id)
        obj=book_tbl.objects.create(name=name,email=email,mobile=mobile,gender=gender,district=district,date=date,test=", ".join(test),doctor_name=doctor_name,user=user)
        obj.save()
        msg="Appoinment Booked"
        return render(request,"book.html",{'msg':msg})
    user_name = request.session.get('name')
    user_email = request.session.get('email')
    user_mobile = request.session.get('mobile')
    data=Doctor_tbl.objects.all()    
    return render(request,"book.html",{'data':data,'name': user_name,'email': user_email,'mobile': user_mobile})

def booktable(request):
    data=book_tbl.objects.all()
    return render(request,'adminhomepage.html',{'data':data})




           


