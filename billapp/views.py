from django.shortcuts import render
from django.http import HttpResponse,HttpResponseRedirect
import MySQLdb
from django.core.files.storage import FileSystemStorage
from datetime import date
from datetime import datetime

import pandas as pd

# Create your views here.
db=MySQLdb.connect("localhost","root","","medicalbill")
c=db.cursor()


def index(request):
    return render(request,"common/index.html")


def adminhome(request):
    return render(request,"admin/adminhome.html")


def userhome(request):
    return render(request,"user/userhome.html")


def employeehome(request):
    did=request.session['did']
    import datetime
    time=datetime.datetime.now().time()
    print(time)
    da=datetime.datetime.now()
    c.execute("insert into staffattendence(eid,logintime,date) values('"+str(did)+"','"+str(time)+"','"+str(da)+"')")
    db.commit()
    return render(request,"employee/employeehome.html")


def delivaryhome(request):
    did=request.session['did']
    import datetime
    time=datetime.datetime.now().time()
    print(time)
    da=datetime.datetime.now()
    c.execute("insert into delivaryattendence(did,logintime,date) values('"+str(did)+"','"+str(time)+"','"+str(da)+"')")
    db.commit()
    return render(request,"delivary/delivaryhome.html")

def dealerhome(request):
    return render(request,"dealer/dealerhome.html")


def login(request):
    msg=""
 
    if request.POST:
        username=request.POST.get("username")
        password=request.POST.get("password")
        qry="select usertype,loginid,username from login where (username='"+str(username)+"' or uname='"+str(username)+"') and password='"+str(password)+"'"
        c.execute(qry)
        data=c.fetchone()
        if data:
            print(data)
            username=data[2]
            request.session["email"]=username
            request.session["loginid"]=data[1]

            if(data[0]=="admin"):
                return HttpResponseRedirect("/adminhome")
            elif(data[0]=="user"):
                c.execute("select * from userreg where email='" + username + "'")
                data=c.fetchone()
                request.session["uid"]=data[0]
                print(request.session["uid"])
                request.session["userid"]=data[0]
                request.session["name"]=data[1]
                return HttpResponseRedirect("/userhome")
            elif(data[0]=="admin"):
                
                return HttpResponseRedirect("/adminhome")
            elif(data[0]=="deliveryBoy"):
                c.execute("select * from deliverboyreg where email='" + username + "'")
                ci=c.fetchone()
                request.session["did"]=ci[0]
                request.session["name"]=ci[1]
                return HttpResponseRedirect("/delivaryhome")
            elif(data[0]=="employee"):
                c.execute("select * from employee where email='" + username + "'")
                ci=c.fetchone()
                request.session["did"]=ci[0]
                request.session["eid"]=ci[0]
                request.session["name"]=ci[1]
                return HttpResponseRedirect("/employeehome")
            elif(data[0]=="dealer"):
                c.execute("select * from dealerreg where email='" + username + "'")
                ci=c.fetchone()
                request.session["did"]=ci[0]
                request.session["eid"]=ci[0]
                request.session["name"]=ci[1]
                return HttpResponseRedirect("/dealerhome")
            else:
                print("vaild")
            db.commit()
        else:
            msg="Invalid username or password"
    return render(request,'common/login.html',{"msg":msg})




def adddealers(request):  
        msg=""
        word=""
        data=""
        if request.POST:
            name=request.POST.get("name")
            email=request.POST.get("email")
            address=request.POST.get("address")
            district=request.POST.get("district")
            phoneno=request.POST.get("phoneno")
            company=request.POST.get("company")
            product=request.POST.get("product")
            password=request.POST.get("password")
            cpassword=request.POST.get("cpassword")
            qry="select usertype,loginid,username from login where username='"+str(email)+"' and password='"+str(password)+"'"
            c.execute(qry)
            data=c.fetchone()
            if data:
                msg="Already Added ."
            else:
                if password==cpassword:
                    qq="select count(*) from dealerreg where email='"+str(email)+"'"
                    c.execute(qq)
                    data=c.fetchone()
                    print(qq)
                    print(data)
                    a=data[0]
                    print(a)
                    if int(a)<1:
                        status='approved'
                        query="insert into dealerreg(name,email,address,phoneno,company,product,district) values('"+str(name)+"','"+str(email)+"','"+str(address)+"','"+str(phoneno)+"','"+str(company)+"','"+str(product)+"','"+str(district)+"')"
                        print(query)
                        c.execute(query)
                        db.commit()
                        usertype='dealer'                    
                        qqq="insert into login(username,password,usertype,status) values('"+str(email)+"','"+str(password)+"','"+str(usertype)+"','"+str(status)+"')"
                        c.execute(qqq)
                        db.commit()
                        msg="Account successfully Created"
                        #return render(request,"common/screg.html",{"msg":msg})
                    else:
                        msg="Allready have an account with same mail id"
                    # return render(request,"common/screg.html",{"msg":msg})
                else:
                    word="Sorry your password and confirm password are not matching"
                # return HttpResponseRedirect("/index/")
        return render(request,"admin/adddealers.html",{"msg":msg,"word":word,"data":data})



def userreg(request):  
        msg=""
        word=""
        data=""
        if request.POST:
            name=request.POST.get("name")
            email=request.POST.get("email")
            address=request.POST.get("address")
            district=request.POST.get("district")
            phoneno=request.POST.get("phoneno")
            password=request.POST.get("password")
            cpassword=request.POST.get("cpassword")
            qry="select usertype,loginid,username from login where username='"+str(email)+"' and password='"+str(password)+"'"
            c.execute(qry)
            data=c.fetchone()
            if data:
                msg="Already Added ."
            else:
                if password==cpassword:
                    qq="select count(*) from userreg where email='"+str(email)+"'"
                    c.execute(qq)
                    data=c.fetchone()
                    print(qq)
                    print(data)
                    a=data[0]
                    print(a)
                    if int(a)<1:
                        status='approved'
                        query="insert into userreg(name,email,address,phoneno,district) values('"+str(name)+"','"+str(email)+"','"+str(address)+"','"+str(phoneno)+"','"+str(district)+"')"
                        print(query)
                        c.execute(query)
                        db.commit()
                        usertype='user'                    
                        qqq="insert into login(username,password,usertype,status) values('"+str(email)+"','"+str(password)+"','"+str(usertype)+"','"+str(status)+"')"
                        c.execute(qqq)
                        db.commit()
                        msg="Account successfully Created"
                        #return render(request,"common/screg.html",{"msg":msg})
                    else:
                        msg="Allready have an account with same mail id"
                    # return render(request,"common/screg.html",{"msg":msg})
                else:
                    word="Sorry your password and confirm password are not matching"
                # return HttpResponseRedirect("/index/")
        return render(request,"common/userreg.html",{"msg":msg,"word":word,"data":data})




def addemployee(request):  
        msg=""
        data=""
        word=""
        if request.POST:
            name=request.POST.get("name")
            email=request.POST.get("email")
            address=request.POST.get("address")
            district=request.POST.get("district")
            phoneno=request.POST.get("phoneno")
            experience=request.POST.get("experience")
            salary=request.POST.get("salary")
            password=request.POST.get("password")
            cpassword=request.POST.get("cpassword")
            qry="select usertype,loginid,username from login where username='"+str(email)+"' and password='"+str(password)+"'"
            c.execute(qry)
            data=c.fetchone()
            if data:
                msg="Already Added ."
            else:
                if password==cpassword:
                    qq="select count(*) from employee where email='"+str(email)+"'"
                    c.execute(qq)
                    data=c.fetchone()
                    print(qq)
                    print(data)
                    a=data[0]
                    print(a)
                    if int(a)<1:
                        status='approved'
                        query="insert into employee(name,email,address,phoneno,experience,salary,district) values('"+str(name)+"','"+str(email)+"','"+str(address)+"','"+str(phoneno)+"','"+str(experience)+"','"+str(salary)+"','"+str(district)+"')"
                        c.execute(query)
                        db.commit()          
                        usertype='employee'                   
                        qqq="insert into login(username,password,usertype,status) values('"+str(email)+"','"+str(password)+"','"+str(usertype)+"','"+str(status)+"')"
                        c.execute(qqq)
                        db.commit()
                        msg="Account successfully Created"
                        #return render(request,"common/screg.html",{"msg":msg})
                    else:
                        msg="Allready have an account with same mail id"
                    # return render(request,"common/screg.html",{"msg":msg})
                else:
                    word="Sorry your password and confirm password are not matching"
        return render(request,"admin/addemployee.html",{"msg":msg,"word":word,"data":data})


def addproduct(request):  
        msg=""
        word=""
        c.execute("select * from category")
        data=c.fetchall()
        c.execute("select * from rack")
        rack=c.fetchall()
        if request.POST:
            productname=request.POST.get("productname")
            category=request.POST.get("category")
            quantity=request.POST.get("quantity")
            description=request.POST.get("description")
            price=request.POST.get("price")
            rack=request.POST.get("rack")
            expdate=request.POST.get("expdate")
            
            if request.FILES["image"]:
                myfile=request.FILES["image"]
                fs=FileSystemStorage()
                filename=fs.save(myfile.name,myfile)
                image=fs.url(filename)
        
            query="insert into product(productname,category,quantity,description,image,price,rack,expdate) values('"+str(productname)+"','"+str(category)+"','"+str(quantity)+"','"+str(description)+"','"+str(image)+"','"+str(price)+"','"+str(rack)+"','"+str(expdate)+"')"
            c.execute(query)
            db.commit()
        return render(request,"admin/addproduct.html",{"msg":msg,"data":data,"rack":rack})



def addcategory(request):  
        msg=""
        word=""
        if request.POST:
            category=request.POST.get("category")
            query="insert into category(category) values('"+str(category)+"')"
            c.execute(query)
            db.commit()
            msg="Added Successfully"    
        return render(request,"admin/addcategory.html",{"msg":msg,"word":word})



def addrack(request):  
        msg=""
        word=""
        if request.POST:
            rackno=request.POST.get("rackno")
            rtype=request.POST.get("rtype")
            position=request.POST.get("position")
            query="insert into rack(rackno,rtype,position) values('"+str(rackno)+"','"+str(rtype)+"','"+str(position)+"')"
            c.execute(query)
            db.commit()
            msg="Added Successfully"    
        return render(request,"admin/addrack.html",{"msg":msg,"word":word})


def update_username_password(request):  
        loginid=request.session['loginid']
        msg=""
        if request.POST:
            username=request.POST.get("username")
            newusername=request.POST.get("newusername")
            password=request.POST.get("password")
            query="update login set username='"+str(newusername)+"',password='"+str(password)+"' where loginid='"+str(loginid)+"'"
            c.execute(query)
            db.commit()
            msg="updated Successfully"  
            return HttpResponseRedirect("/login")  
        return render(request,"admin/update_username_password.html",{"msg":msg})



def adminviewdealers(request):  
        c.execute("select * from dealerreg")
        data=c.fetchall()
        return render(request,"admin/viewdealers.html",{"data":data})
def adminupdatedealers(request): 
    if request.GET:
        did=request.GET.get("id") 
        c.execute("select * from dealerreg where did='"+str(did)+"'")
        data=c.fetchone()
    if request.POST:
        name=request.POST.get("name")
        email=request.POST.get("email")
        address=request.POST.get("address")
        phoneno=request.POST.get("phoneno")
        company=request.POST.get("company")
        product=request.POST.get("product")
        query="update dealerreg set name='"+str(name)+"',email='"+str(email)+"',address='"+str(address)+"',phoneno='"+str(phoneno)+"',company='"+str(company)+"',product='"+str(product)+"' where did='"+str(did)+"'"
        c.execute(query)
        db.commit()
        return HttpResponseRedirect("/adminviewdealers")

    return render(request,"admin/updatedealer.html",{"data":data})

def admindeletedealers(request): 
    if request.GET:
        did=request.GET.get("id") 
        c.execute("delete from dealerreg where did='"+str(did)+"'")
        db.commit()
    return HttpResponseRedirect("/adminviewdealers")



def adminviewproducts(request):  
        c.execute("select product.*,rack.* from product join rack on product.rack=rack.rid")
        data=c.fetchall()
        return render(request,"admin/viewproduct.html",{"data":data})

def adminupdateproduct(request): 
    if request.GET:
        pid=request.GET.get("id") 
        c.execute("select * from product where pid='"+str(pid)+"'")
        data=c.fetchone()
    if request.POST:
        productname=request.POST.get("productname")
        category=request.POST.get("category")
        quantity=request.POST.get("quantity")
        description=request.POST.get("description")
        price=request.POST.get("price")
        query="update product set productname='"+str(productname)+"',category='"+str(category)+"',quantity='"+str(quantity)+"',description='"+str(description)+"',price='"+str(price)+"' where pid='"+str(pid)+"'"
        c.execute(query)
        db.commit()
        return HttpResponseRedirect("/adminviewproducts")

    return render(request,"admin/updateproduct.html",{"data":data})

def admindeleteproduct(request): 
    if request.GET:
        pid=request.GET.get("id") 
        c.execute("delete from product where pid='"+str(pid)+"'")
        db.commit()
    return HttpResponseRedirect("/adminviewproducts")




def adminviewemployee(request):  
        c.execute("select * from employee")
        data=c.fetchall()
        return render(request,"admin/viewemployee.html",{"data":data})

def adminupdateemployee(request): 
    if request.GET:
        eid=request.GET.get("id") 
        c.execute("select * from employee where eid='"+str(eid)+"'")
        data=c.fetchone()
    if request.POST:
        name=request.POST.get("name")
        email=request.POST.get("email")
        address=request.POST.get("address")
        district=request.POST.get("district")
        phoneno=request.POST.get("phoneno")
        experience=request.POST.get("experience")
        salary=request.POST.get("salary")
        query="update employee set name='"+str(name)+"',email='"+str(email)+"',address='"+str(address)+"',district='"+str(district)+"',phoneno='"+str(phoneno)+"',experience='"+str(experience)+"',salary='"+str(salary)+"' where eid='"+str(eid)+"'"
        c.execute(query)
        db.commit()
        return HttpResponseRedirect("/adminviewemployee")

    return render(request,"admin/updateemployee.html",{"data":data})

def admindeleteemployee(request): 
    if request.GET:
        eid=request.GET.get("id") 
        c.execute("delete from employee where eid='"+str(eid)+"'")
        db.commit()
    return HttpResponseRedirect("/adminviewemployee")


def adminviewoutofstockproducts(request):  
    quantity=0
    c.execute("select * from product where quantity<='"+str(quantity)+"'")
    data=c.fetchall()
    return render(request,"admin/viewoutofstockproduct.html",{"data":data})



def addtooutofstock(request):  
        msg=""
        word=""
        pid=request.GET.get("id")
        c.execute("select * from product where pid='"+str(pid)+"'")
        data=c.fetchone()
        print(data)
        if data:
            productname=data[1]
            category=data[2]
            description=data[4]
            price=data[6]
            rack=data[7]
            
           
            query="insert into outofstock(productname,category,description,price,rack) values('"+str(productname)+"','"+str(category)+"','"+str(description)+"','"+str(price)+"','"+str(rack)+"')"
            c.execute(query)
            db.commit()

        return HttpResponseRedirect("/adminviewoutofstockproducts")



def addtoexpiredproduct(request):  
        msg=""
        word=""
        pid=request.GET.get("id")
        c.execute("select * from product where pid='"+str(pid)+"'")
        data=c.fetchone()
        print(data)
        if data:
            productname=data[1]
            category=data[2]
            description=data[4]
            price=data[5]
            rack=data[6]
            
           
            query="insert into expiredproduct(productname,category,description,price,rack) values('"+str(productname)+"','"+str(category)+"','"+str(description)+"','"+str(price)+"','"+str(rack)+"')"
            c.execute(query)
            db.commit()

        return HttpResponseRedirect("/adminviewexpiredproduct")



def adminviewproductforbooking(request):  
    c.execute("select * from product")
    data=c.fetchall()
    if request.POST:
        search=request.POST.get("search")
        c.execute("select * from product where productname='"+str(search)+"' or category='"+str(search)+"'")
        data=c.fetchall()

    return render(request,"admin/viewproductforbooking.html",{"data":data})

import datetime
def adminaddtocart(request):  
    data=msg=""
    uid='admin'
    if request.GET:
        pid=request.GET.get("id")
        c.execute("select product.*,rack.* from product join rack on product.rack=rack.rid where pid='"+str(pid)+"'")
        data=c.fetchone()
        print(data)
        price=data[6]
        qt=data[3]
    if request.POST:
        quantity=request.POST.get("quantity")
        if int(qt)>int(quantity):
            date=datetime.datetime.now()
            total=int(quantity)*int(price)
            a="insert into cart(uid,quantityneeded,status,pid,date,total) values('admin','"+str(quantity)+"','addedtocart','"+str(pid)+"','"+str(date)+"','"+str(total)+"')"
            c.execute(a)
            db.commit()
        else:
            msg="sorry Quantity Not Available"
    return render(request,"admin/quickview.html",{"i":data,"msg":msg})



def adminviewcart(request):
    date=datetime.datetime.now()
    uid='admin'
    totalamount=total=""
    c.execute("select product.*,cart.* from product join cart on product.pid=cart.pid where cart.uid='admin' and cart.status='addedtocart'")
    data=c.fetchall()
    print(data)
    c.execute("select sum(total) from cart where cart.uid='"+str(uid)+"' and cart.status='addedtocart'")
    totalamount=c.fetchall()
    total=totalamount[0]
    print(total)
    
    if request.POST:
        name=request.POST.get("name")
        address=request.POST.get("address")
        pincode=request.POST.get("pincode")
        post=request.POST.get("post")
        landmark=request.POST.get("landmark")
        phoneno=request.POST.get("phoneno")

        c.execute("select * from cart where cart.uid='"+str(uid)+"' and cart.status='addedtocart'")
        data=c.fetchall()
        i="select sum(total) from cart where cart.uid='"+str(uid)+"' and cart.status='addedtocart'"
        print(i)
        c.execute(i)
        totalamount=c.fetchone()
        total=totalamount[0]
        print(total)
        for i in data:
            cid=i[0]
            a="insert into booking(cid,uid,status,date) values('"+str(cid)+"','admin','booked','"+str(date)+"')"
            c.execute(a)
            db.commit()
            query="update cart set status='booked' where cartid='"+str(cid)+"'"
            c.execute(query)
            db.commit()
            query="select quantityneeded,pid from cart  where cartid='"+str(cid)+"'"
            c.execute(query)
            q=c.fetchone()
            qneeded=q[0]
            pid=q[1]
            query="select *  from product  where pid='"+str(pid)+"'"
            c.execute(query)
            product=c.fetchone()
            tquantity=product[3]
            newquantity=int(tquantity)-int(qneeded)
            query="update  product set quantity='"+str(newquantity)+"' where pid='"+str(pid)+"'"
            c.execute(query)
            db.commit()
            query="select *  from product  where pid='"+str(pid)+"' and description  LIKE '%prescription%'	"
            c.execute(query)
            f=c.fetchone()
            if f:

                return HttpResponseRedirect("/adminaddprescription")
            else:
                return HttpResponseRedirect("/adminviewbooking")

        return HttpResponseRedirect("/adminaddprescription")

    return render(request,"admin/viewcart.html",{"data":data,"totalamount":total})



def adminaddprescription(request): 
    msg=""
    date=datetime.datetime.now()
    if request.POST:
        hdetails=request.POST.get("hdetails")
        ddetails=request.POST.get("ddetails")
        description=request.POST.get("description")
        if request.FILES["image"]:
            myfile=request.FILES["image"]
            fs=FileSystemStorage()
            filename=fs.save(myfile.name,myfile)
            image=fs.url(filename)
            user='admin'
        a="insert into prescription(hospitaldetails,doctordetails,description,status,image,user) values('"+str(hdetails)+"','"+str(ddetails)+"','"+str(description)+"','added','"+str(image)+"','"+str(user)+"')"
        c.execute(a)
        db.commit()
        return HttpResponseRedirect("/adminaddprescription")
    return render(request,"admin/addprescription.html",{"msg":msg})


def admindeletefromcart(request):
    cid=request.GET.get("id") 
    xx="delete from cart where cartid='"+str(cid)+"'"
    print(xx) 
    c.execute(xx)
    db.commit()
    return HttpResponseRedirect("/adminviewcart")


from datetime import timedelta
def adminviewexpiredproduct(request):  
    quantity=0
    date=datetime.datetime.now()+timedelta(days=5)
    c.execute("select * from product where expdate<='"+str(date)+"'")
    data=c.fetchall()
    return render(request,"admin/viewexpiredproduct.html",{"data":data})

def adminviewfeedback(request): 
    c.execute("select userreg.*,feedback.* from userreg join feedback on userreg.uid=feedback.uid")
    data=c.fetchall()
    print(data)
    return render(request,"admin/viewfeedback.html",{"data":data})

def adminreplyfeedback(request):
    msg="" 
    fid=request.GET.get("id")
    if request.POST:
        reply=request.POST.get("reply")
        op="update feedback set reply='"+str(reply)+"' where fid='"+str(fid)+"'"
        c.execute(op)
        db.commit()
        msg="Added Successfully."
    return render(request,"admin/replyfeedback.html",{"msg":msg})



def adminviewbooking(request): 
    c.execute("select userreg.*,booking.*,cart.*,product.* from userreg join booking on userreg.uid=booking.uid join cart on booking.cid=cart.cartid join product on product.pid=cart.pid")
    data=c.fetchall()
    print(data)
    if request.GET:
        bid=request.GET.get("bid")
        cid=request.GET.get("cid")
        c.execute("delete from booking where bookid='"+str(bid)+"'")
        c.execute("delete from cart where cartid='"+str(cid)+"'")
        db.commit()
    return render(request,"admin/adminviewbookings.html",{"data":data})



def adminviewsalesreport(request): 
    c.execute("select userreg.*,booking.*,cart.*,product.* from userreg join booking on userreg.uid=booking.uid join cart on booking.cid=cart.cartid join product on product.pid=cart.pid")
    data=c.fetchall()
    print(data)
    if request.POST:
        month=request.POST.get("month")
        c.execute("select userreg.*,booking.*,cart.* from userreg join booking on userreg.uid=booking.uid join cart on booking.cid=cart.cartid join product on product.pid=cart.pid where monthname(booking.date)='"+str(month)+"'")
        data=c.fetchall()
    return render(request,"admin/adminviewsalesreport.html",{"data":data})




def adminchangepassword(request):
    msg=""
    if request.POST:
        uname=request.POST.get("email")
        oldpassword=request.POST.get("oldpassword")
        newpassword=request.POST.get("newpassword")
        cpassword=request.POST.get("cpassword")
        print(oldpassword)
        if newpassword==cpassword:
            c.execute("update login set uname='"+str(uname)+"',password='"+str(newpassword)+"' where username='"+str(uname)+"'")
            db.commit()
        else:
            msg="Password And Confirm Password Are not matching"
    return render(request,"admin/changepassword.html",{"msg":msg})
    



def delivarychangepassword(request):
    msg=""
    if request.POST:
        uname=request.POST.get("email")
        oldpassword=request.POST.get("oldpassword")
        newpassword=request.POST.get("newpassword")
        cpassword=request.POST.get("cpassword")
        print(oldpassword)
        if newpassword==cpassword:
            c.execute("update login set uname='"+str(uname)+"',password='"+str(newpassword)+"' where username='"+str(uname)+"'")
            db.commit()
        else:
            msg="Password And Confirm Password Are not matching"
    return render(request,"delivary/changepassword.html",{"msg":msg})
    



def adminviewattendence(request): 
    c.execute("select staffattendence.*,employee.* from staffattendence join employee on staffattendence.eid=employee.eid")
    data=c.fetchall()
    print(data)
    return render(request,"admin/adminviewattendence.html",{"data":data})



def adminviewdelivaryattendence(request): 
    c.execute("select delivaryattendence.*,deliverboyreg.* from delivaryattendence join deliverboyreg on delivaryattendence.did=deliverboyreg.did")
    data=c.fetchall()
    print(data)
    return render(request,"admin/adminviewattendence.html",{"data":data})


def adminviewforgotpasswordrequest(request): 
    type1='employee'
    c.execute("select forgotrequest.*,employee.* from forgotrequest join employee on forgotrequest.eid=employee.eid ")
    data=c.fetchall()
    print(data)
    return render(request,"admin/adminviewforgotpasswordrequest.html",{"data":data})


def adminviewforgotpasswordrequestfromdealer(request): 
    c.execute("select forgotrequest.*,dealerreg.* from forgotrequest join dealerreg on forgotrequest.did=dealerreg.did")
    data=c.fetchall()
    print(data)
    return render(request,"admin/adminviewforgotpasswordrequestfromdealer.html",{"data":data})



def adminchangeemployeepassword(request): 
    if request.GET:
        eid=request.GET.get("eid")
    msg=""
    if request.POST: 
        uname=request.POST.get("email")
        newpassword=request.POST.get("newpassword")
        cpassword=request.POST.get("cpassword")
        if newpassword==cpassword:
            c.execute("update login set uname='"+str(uname)+"' password='"+str(newpassword)+"' where username='"+str(uname)+"'")
            db.commit()
        else:
            msg="Password And Confirm Password Are not matching"
    return render(request,"admin/changeemployeepassword.html",{"msg":msg})



def adminchangedealerpassword(request): 
    if request.GET:
        eid=request.GET.get("eid")
    msg=""
    if request.POST: 
        uname=request.POST.get("email")
        newpassword=request.POST.get("newpassword")
        cpassword=request.POST.get("cpassword")
        if newpassword==cpassword:
            c.execute("update login set uname='"+str(uname)+"' password='"+str(newpassword)+"' where username='"+str(uname)+"'")
            db.commit()
        else:
            msg="Password And Confirm Password Are not matching"
    return render(request,"admin/changedealerpassword.html",{"msg":msg})



def adminadddemand(request): 
    msg=""
    date=datetime.datetime.now()
    if request.POST:
        medicinename=request.POST.get("medicinename")
        customername=request.POST.get("customername")
        phonenumber=request.POST.get("phonenumber")
        a="insert into demand(medicinename,customername,phonenumber,status) values('"+str(medicinename)+"','"+str(customername)+"','"+str(phonenumber)+"','added')"
        c.execute(a)
        db.commit()
        msg="Added Successfully"
    return render(request,"admin/adddemand.html",{"msg":msg})




def adminviewdealerbill(request): 
    c.execute("select dealerreg.*,dealerbill.* from dealerreg join dealerbill on dealerreg.did=dealerbill.did")
    data=c.fetchall()
    print(data)
    return render(request,"admin/adminviewdealerbill.html",{"data":data})


def adminviewdemandedproduct(request): 
    c.execute("select * from demand")
    data=c.fetchall()
    print(data)
    return render(request,"admin/adminviewdemand.html",{"data":data})


def adminnotifydealer(request): 
    if request.GET:
        demandidid=request.GET.get("demandidid")
    msg=""
    c.execute("select * from dealerreg")
    data=c.fetchall()
    if request.POST: 
        dealerid=request.POST.get("dealerid")
        quantityneeded=request.POST.get("quantityneeded")
        
        c.execute("update demand set status='added',dealerid='"+str(dealerid)+"',quantityneeded='"+str(quantityneeded)+"' where did='"+str(demandidid)+"'")
        db.commit()
        msg="Added Successfully"
    return render(request,"admin/adminnotifydealer.html",{"msg":msg,"data":data})


def adminviewoutofstockfornotify(request): 
    c.execute("select * from outofstock where status='' ")
    data=c.fetchall()
    print(data)
    return render(request,"admin/adminviewoutofstocknotify.html",{"data":data})


def adminnotifydealeraboutoutofstock(request): 
    if request.GET:
        demandidid=request.GET.get("sid")
    msg=""
    c.execute("select * from dealerreg")
    data=c.fetchall()
    if request.POST: 
        dealerid=request.POST.get("dealerid")
        quantityneeded=request.POST.get("quantityneeded")
        
        c.execute("update outofstock set status='added',dealerid='"+str(dealerid)+"',quantityneeded='"+str(quantityneeded)+"' where oid='"+str(demandidid)+"'")
        db.commit()
        msg="Added Successfully"
    return render(request,"admin/adminnotifydealer.html",{"msg":msg,"data":data})

def adminviewoutofexpiredproductfornotify(request): 
    c.execute("select * from expiredproduct where status='' ")
    data=c.fetchall()
    print(data)
    return render(request,"admin/adminviewexpiredproductnotify.html",{"data":data})

def adminnotifydealeraboutexpiredproduct(request): 
    if request.GET:
        demandidid=request.GET.get("sid")
    msg=""
    c.execute("select * from dealerreg")
    data=c.fetchall()
    if request.POST: 
        dealerid=request.POST.get("dealerid")
        quantityneeded=request.POST.get("quantityneeded")
        
        c.execute("update  expiredproduct set status='added',dealerid='"+str(dealerid)+"',quantityneeded='"+str(quantityneeded)+"' where oid='"+str(demandidid)+"'")
        db.commit()
        msg="Added Successfully"
    return render(request,"admin/adminnotifydealer.html",{"msg":msg,"data":data})



############       USER #############

def userviewproducts(request):  
    c.execute("select * from product")
    data=c.fetchall()
    if request.POST:
        s=request.POST.get("search")
        c.execute("select * from product where productname='"+str(s)+"' or category='"+str(s)+"'")
        data=c.fetchall()
        return render(request,"user/viewproduct.html",{"data":data})

    return render(request,"user/viewproduct.html",{"data":data})

def userviewfeedback(request):  
    c.execute("select userreg.*,feedback.* from feedback join userreg on feedback.uid=userreg.uid")
    data=c.fetchall()
    return render(request,"user/viewfeedback.html",{"data":data})


import datetime
# def addtocart(request):  
#     data=""
#     uid=request.session['uid']
#     if request.GET:
#         pid=request.GET.get("id")
#         c.execute("select * from product where pid='"+str(pid)+"'")
#         data=c.fetchone()
#     if request.POST:
#         quantity=request.POST.get("quantity")
#         date=datetime.datetime.now()
#         a="insert into cart(uid,quantityneeded,status,pid,date) values('"+str(uid)+"','"+str(quantity)+"','addedtocart','"+str(pid)+"','"+str(date)+"')"
#         c.execute(a)
#         db.commit()
#     return render(request,"admin/quickview.html",{"i":data})



def addtocart(request):  
    data=msg=""
    uid=request.session['uid']
    if request.GET:
        pid=request.GET.get("id")
        c.execute("select product.*,rack.* from product join rack on product.rack=rack.rid where pid='"+str(pid)+"'")
        data=c.fetchone()
        print(data)
        price=data[6]
        qt=data[3]
    if request.POST:
        quantity=request.POST.get("quantity")
        if int(qt)>int(quantity):
            date=datetime.datetime.now()
            total=int(quantity)*int(price)
            a="insert into cart(uid,quantityneeded,status,pid,date,total) values('"+str(uid)+"','"+str(quantity)+"','booked','"+str(pid)+"','"+str(date)+"','"+str(total)+"')"
            c.execute(a)
            db.commit()
            return HttpResponseRedirect("/userviewcart")
        else:
            msg="NO Quantity"
    return render(request,"user/quickview.html",{"i":data,"msg":msg})


def userviewcart(request):
    date=datetime.datetime.now()
    uid=request.session['uid']  
    cc="select product.*,cart.* from product join cart on product.pid=cart.pid where cart.uid='"+str(uid)+"' and cart.status='booked'"
    print(cc)
    c.execute(cc)
    data=c.fetchall()
    # pid=data[0]
     
    c.execute("select * from delivaryaddress where uid='"+str(uid)+"'")
    delivary=c.fetchall()
    if request.POST:
        name=request.POST.get("name")
        address=request.POST.get("address")
        pincode=request.POST.get("pincode")
        post=request.POST.get("post")
        landmark=request.POST.get("landmark")
        phoneno=request.POST.get("phoneno")
        if delivary:
            query="update delivaryaddress set name='"+str(name)+"',address='"+str(address)+"',address='"+str(address)+"',pincode='"+str(pincode)+"',post='"+str(post)+"',landmark='"+str(landmark)+"',phoneno='"+str(phoneno)+"' where uid='"+str(uid)+"'"
            c.execute(query)
            db.commit()
        else:
            a="insert into delivaryaddress(name,address,pincode,post,landmark,phoneno,uid) values('"+str(name)+"','"+str(address)+"','"+str(pincode)+"','"+str(post)+"','"+str(landmark)+"','"+str(phoneno)+"','"+str(uid)+"')"
            c.execute(a)
            db.commit()
        print("*"*100)
        xx="select * from cart where cart.uid='"+str(uid)+"' and cart.status='booked'"
        print(xx)
        c.execute(xx)
        data=c.fetchall()
        print(data)
        for i in data:
            cid=i[0]
            a="insert into booking(cid,uid,status,date) values('"+str(cid)+"','"+str(uid)+"','booked','"+str(date)+"')"
            print(a)
            c.execute(a)
            db.commit()
            query="update cart set status='booked' where cartid='"+str(cid)+"'"
            print(query)
            c.execute(query)
            db.commit()
        cc="select product.*,cart.* from product join cart on product.pid=cart.pid where cart.uid='"+str(uid)+"' and cart.status='booked' and cart.cartid='"+str(cid)+"'"
        print(cc)
        c.execute(cc)
        data=c.fetchone()
        pid=data[0]
        qu="select *  from product  where pid='"+str(pid)+"' and description  LIKE '%prescription%'	"
        c.execute(qu)
        f=c.fetchone()
        if f:

            return HttpResponseRedirect("/addprescription")
        else:
            return HttpResponseRedirect("/userviewbooking")

        # return HttpResponseRedirect("/userviewcart")

    return render(request,"user/viewcart.html",{"data":data,"delivary":delivary})



def deletefromcart(request):
    cid=request.GET.get("id") 
    xx="delete from cart where cartid='"+str(cid)+"'"
    print(xx) 
    c.execute(xx)
    db.commit()
    return HttpResponseRedirect("/userviewcart")


def addprescription(request): 
    msg=""
    if request.POST:
        hdetails=request.POST.get("hdetails")
        ddetails=request.POST.get("ddetails")
        description=request.POST.get("description")
        if request.FILES["image"]:
            myfile=request.FILES["image"]
            fs=FileSystemStorage()
            filename=fs.save(myfile.name,myfile)
            image=fs.url(filename)
        a="insert into prescription(hospitaldetails,doctordetails,description,status,image) values('"+str(hdetails)+"','"+str(ddetails)+"','"+str(description)+"','added','"+str(image)+"')"
        c.execute(a)
        db.commit()
        return HttpResponseRedirect("/addprescription")
    return render(request,"user/sendpresciption.html",{"msg":msg})


def addfeedback(request): 
    msg=""
    if request.POST:
        feedback=request.POST.get("feedback")
        uid=request.session['uid']
        a="insert into feedback(uid,feedback) values('"+str(uid)+"','"+str(feedback)+"')"
        c.execute(a)
        db.commit()
        return HttpResponseRedirect("/addfeedback")
    return render(request,"user/feedback.html",{"msg":msg})



def useradddemand(request): 
    msg=""
    date=datetime.datetime.now()
    if request.POST:
        medicinename=request.POST.get("medicinename")
        customername=request.POST.get("customername")
        phonenumber=request.POST.get("phonenumber")
        a="insert into demand(medicinename,customername,phonenumber,status) values('"+str(medicinename)+"','"+str(customername)+"','"+str(phonenumber)+"','added')"
        c.execute(a)
        db.commit()
        msg="Added Successfully"
    return render(request,"user/adddemand.html",{"msg":msg})



def userviewbooking(request): 
    uid=request.session['uid']
    c.execute("select userreg.*,booking.*,cart.*,product.* from userreg join booking on userreg.uid=booking.uid join cart on booking.cid=cart.cartid join product on product.pid=cart.pid where userreg.uid='"+str(uid)+"'")
    data=c.fetchall()
    print(data)
    if request.GET:
        bid=request.GET.get("bid")
        cid=request.GET.get("cid")
        c.execute("delete from booking where bookid='"+str(bid)+"'")
        c.execute("delete from cart where cartid='"+str(cid)+"'")
        db.commit()
    return render(request,"user/viewbookings.html",{"data":data})

####################         EMPLOYEEEEE       ###########################################




def profile(request):  
    eid=request.session['eid']
    c.execute("select * from employee where eid='"+str(eid)+"'")
    data=c.fetchall()
    if request.POST:
        id=request.POST.get("id")
        a="insert into forgotrequest(eid,status,type) values('"+str(id)+"','requested','employee')"
        c.execute(a)
        db.commit()

    return render(request,"employee/profile.html",{"data":data})



def employeeviewproducts(request):  
        c.execute("select product.*,rack.* from product join rack on product.rack=rack.rid")
        data=c.fetchall()
        return render(request,"employee/viewproduct.html",{"data":data})



def employeeupdateproduct(request): 
    if request.GET:
        pid=request.GET.get("id") 
        c.execute("select * from product where pid='"+str(pid)+"'")
        data=c.fetchone()
    if request.POST:
        productname=request.POST.get("productname")
        category=request.POST.get("category")
        quantity=request.POST.get("quantity")
        description=request.POST.get("description")
        price=request.POST.get("price")
        query="update product set productname='"+str(productname)+"',category='"+str(category)+"',quantity='"+str(quantity)+"',description='"+str(description)+"',price='"+str(price)+"' where pid='"+str(pid)+"'"
        c.execute(query)
        db.commit()
        return HttpResponseRedirect("/employeeviewproducts")

    return render(request,"employee/updateproduct.html",{"data":data})

def employeedeleteproduct(request): 
    if request.GET:
        pid=request.GET.get("id") 
        c.execute("delete from product where pid='"+str(pid)+"'")
        db.commit()
    return HttpResponseRedirect("/employeeviewproducts")



def employeeviewoutofstockproducts(request):  
    quantity=0
    c.execute("select * from product where quantity<='"+str(quantity)+"'")
    data=c.fetchall()
    return render(request,"employee/employeeviewoutofstockproduct.html",{"data":data})


def employeeaddtooutofstock(request):  
        msg=""
        word=""
        pid=request.GET.get("id")
        c.execute("select * from product where pid='"+str(pid)+"'")
        data=c.fetchone()
        print(data)
        if data:
            productname=data[1]
            category=data[2]
            description=data[4]
            price=data[5]
            rack=data[6]
            
           
            query="insert into outofstock(productname,category,description,price,rack) values('"+str(productname)+"','"+str(category)+"','"+str(description)+"','"+str(price)+"','"+str(rack)+"')"
            c.execute(query)
            db.commit()

        return HttpResponseRedirect("/employeeviewoutofstockproducts")



def employeeadddemand(request): 
    msg=""
    date=datetime.datetime.now()
    if request.POST:
        medicinename=request.POST.get("medicinename")
        customername=request.POST.get("customername")
        phonenumber=request.POST.get("phonenumber")
        a="insert into demand(medicinename,customername,phonenumber,status) values('"+str(medicinename)+"','"+str(customername)+"','"+str(phonenumber)+"','added')"
        c.execute(a)
        db.commit()
        msg="Added Successfully"
    return render(request,"employee/adddemand.html",{"msg":msg})



def employeeviewproductforbooking(request):  
    c.execute("select * from product")
    data=c.fetchall()
    if request.POST:
        search=request.POST.get("search")
        c.execute("select * from product where productname='"+str(search)+"' or category='"+str(search)+"'")
        data=c.fetchall()
    return render(request,"employee/viewproductforbooking.html",{"data":data})


def employeeaddtocart(request):  
    data=msg=""
    uid='employee'
    if request.GET:
        pid=request.GET.get("id")
        c.execute("select product.*,rack.* from product join rack on product.rack=rack.rid where pid='"+str(pid)+"'")
        data=c.fetchone()
        print(data)
        price=data[6]
        qt=data[3]
    if request.POST:
        quantity=request.POST.get("quantity")
        if int(qt)>int(quantity):
            date=datetime.datetime.now()
            total=int(quantity)*int(price)
            a="insert into cart(uid,quantityneeded,status,pid,date,total) values('employee','"+str(quantity)+"','booked','"+str(pid)+"','"+str(date)+"','"+str(total)+"')"
            c.execute(a)
            db.commit()
            return HttpResponseRedirect("/employeeviewcart")
        else:
            msg="No Quantity"
    return render(request,"employee/employeequickview.html",{"i":data,"msg":msg})




def employeeviewcart(request):
    date=datetime.datetime.now()
    uid='employee'
    totalamount=total=""
    c.execute("select product.*,cart.* from product join cart on product.pid=cart.pid where cart.uid='employee' and cart.status='addedtocart'")
    data=c.fetchall()
    print(data)
    c.execute("select sum(total) from cart where cart.uid='"+str(uid)+"' and cart.status='addedtocart'")
    totalamount=c.fetchall()
    total=totalamount[0]
    print(total)
    
    if request.POST:
        name=request.POST.get("name")
        address=request.POST.get("address")
        pincode=request.POST.get("pincode")
        post=request.POST.get("post")
        landmark=request.POST.get("landmark")
        phoneno=request.POST.get("phoneno")

        c.execute("select * from cart where cart.uid='"+str(uid)+"' and cart.status='addedtocart'")
        data=c.fetchall()
        i="select sum(total) from cart where cart.uid='"+str(uid)+"' and cart.status='addedtocart'"
        print(i)
        c.execute(i)
        totalamount=c.fetchone()
        total=totalamount[0]
        print(total)
        for i in data:
            cid=i[0]
            a="insert into booking(cid,uid,status,date) values('"+str(cid)+"','admin','booked','"+str(date)+"')"
            c.execute(a)
            db.commit()
            query="update cart set status='booked' where cartid='"+str(cid)+"'"
            c.execute(query)
            db.commit()
            query="select quantityneeded,pid from cart  where cartid='"+str(cid)+"'"
            c.execute(query)
            q=c.fetchone()
            qneeded=q[0]
            pid=q[1]
            query="select *  from product  where pid='"+str(pid)+"'"
            c.execute(query)
            product=c.fetchone()
            tquantity=product[3]
            newquantity=int(tquantity)-int(qneeded)
            query="update product set quantity='"+str(newquantity)+"' where pid='"+str(pid)+"'"
            c.execute(query)
            db.commit()
            query="select *  from product  where pid='"+str(pid)+"' and description  LIKE '%prescription%'	"
            c.execute(query)
            f=c.fetchone()
            if f:

                return HttpResponseRedirect("/employeeaddprescription")
            else:
                return HttpResponseRedirect("/employeeviewbooking")


    return render(request,"employee/viewcart.html",{"data":data,"totalamount":total})


def employeeaddprescription(request): 
    msg=""
    date=datetime.datetime.now()
    if request.POST:
        hdetails=request.POST.get("hdetails")
        ddetails=request.POST.get("ddetails")
        description=request.POST.get("description")
        if request.FILES["image"]:
            myfile=request.FILES["image"]
            fs=FileSystemStorage()
            filename=fs.save(myfile.name,myfile)
            image=fs.url(filename)
            user='employee'
        a="insert into prescription(hospitaldetails,doctordetails,description,status,image,user) values('"+str(hdetails)+"','"+str(ddetails)+"','"+str(description)+"','added','"+str(image)+"','"+str(user)+"')"
        c.execute(a)
        db.commit()
        return HttpResponseRedirect("/employeeaddprescription")
    return render(request,"employee/addprescription.html",{"msg":msg})


def employeeviewbooking(request): 
    c.execute("select userreg.*,booking.*,cart.*,product.* from userreg join booking on userreg.uid=booking.uid join cart on booking.cid=cart.cartid join product on product.pid=cart.pid where booking.status='booked'")
    data=c.fetchall()
    if request.GET:
        bid=request.GET.get("bid")
        cid=request.GET.get("cid")
        c.execute("delete from booking where bookid='"+str(bid)+"'")
        c.execute("delete from cart where cartid='"+str(cid)+"'")
        db.commit()
    return render(request,"employee/employeeviewbookings.html",{"data":data})






def employeeapprovebooking(request): 
    if request.GET:
        bid=request.GET.get("bid")
        cid=request.GET.get("cid")
        c.execute("update  booking  set status='approved' where bookid='"+str(bid)+"'")
        c.execute("update  cart  set status='approved'  where cartid='"+str(cid)+"'")
        db.commit()
        return HttpResponseRedirect("/employeeviewstatusbooking")
    return render(request,"employee/employeeviewbookings.html")


def employeeviewstatusbooking(request): 
    c.execute("select userreg.*,booking.*,cart.*,product.* from userreg join booking on userreg.uid=booking.uid join cart on booking.cid=cart.cartid join product on product.pid=cart.pid ")
    data=c.fetchall()
    print(data)
    if request.GET:
        bid=request.GET.get("bid")
        cid=request.GET.get("cid")
        c.execute("delete from booking where bookid='"+str(bid)+"'")
        c.execute("delete from cart where cartid='"+str(cid)+"'")
        db.commit()
        return HttpResponseRedirect("/employeeviewstatusbooking")
    return render(request,"employee/employeeviewbookings.html",{"data":data})


def employeedeletefromcart(request):
    cid=request.GET.get("id") 
    xx="delete from cart where cartid='"+str(cid)+"'"
    print(xx) 
    c.execute(xx)
    db.commit()
    return HttpResponseRedirect("/employeeviewcart")



#################### DEALER ######################################


def dealeraddbill(request): 
    msg=""
    date=datetime.datetime.now()
    did=request.session['did']
    if request.POST:
        if request.FILES["image"]:
                myfile=request.FILES["image"]
                fs=FileSystemStorage()
                filename=fs.save(myfile.name,myfile)
                image=fs.url(filename)
        a="insert into dealerbill(did,image,status) values('"+str(did)+"','"+str(image)+"','added')"
        c.execute(a)
        db.commit()
        msg="Added Successfully"
    return render(request,"dealer/addbill.html",{"msg":msg})



def dealerviewdemand(request): 
    did=request.session['did']
    c.execute("select * from demand where dealerid='"+str(did)+"'")
    data=c.fetchall()
    if request.GET:
        demandid=request.GET.get("demandid")
        c.execute("update demand set status='verified' where did='"+str(demandid)+"'")
        db.commit()
        return HttpResponseRedirect("/dealerviewdemand")
    return render(request,"dealer/dealerviewdemand.html",{"data":data})


def dealerviewoutofstock(request): 
    did=request.session['did']
    c.execute("select * from outofstock where dealerid='"+str(did)+"'")
    data=c.fetchall()
    if request.GET:
        demandid=request.GET.get("demandid")
        c.execute("update outofstock set status='verified' where oid='"+str(demandid)+"'")
        db.commit()
        return HttpResponseRedirect("/dealerviewoutofstock")
    return render(request,"dealer/dealerviewoutofstock.html",{"data":data})



def dealerprofile(request):  
    did=request.session['did']
    c.execute("select * from dealerreg where did='"+str(did)+"'")
    data=c.fetchall()
    return render(request,"dealer/dealerprofile.html",{"data":data})





def dealerchangepassword(request): 
    if request.GET:
        eid=request.GET.get("eid")
    msg=""
    if request.POST: 
        uname=request.POST.get("email")
        newpassword=request.POST.get("newpassword")
        cpassword=request.POST.get("cpassword")
        if newpassword==cpassword:
            c.execute("update login set uname='"+str(uname)+"',password='"+str(newpassword)+"' where username='"+str(uname)+"'")
            db.commit()
        else:
            msg="Password And Confirm Password Are not matching"
    return render(request,"dealer/changepassword.html",{"msg":msg})




###$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$

# def delivaryhome(request):
#     email=request.session['email']
#     qry="SELECT * FROM deliverboyreg WHERE email IN(SELECT username FROM login WHERE `username`='"+email+"' AND`status`='approved')"
#     c.execute(qry)
#     data=c.fetchall()
#     if request.POST:
#         name=request.POST.get('name')
#         dist=request.POST.get('dist')
#         mob=request.POST.get('mob')
#         address=request.POST.get('address')
#         qry1="UPDATE `deliverboyreg` SET `name`='"+str(name)+"',`email`='"+str(dist)+"',`address`='"+str(address)+"',`phoneno`='"+str(mob)+"',`district`='' WHERE `email`='"+email+"'"
#         c.execute(qry1)
#         data=c.fetchall()   
#     return render(request,"delivary/delivaryhome.html",{"data":data})

def verifyBoy(request):
    status=request.GET.get("status")
    url=request.GET.get("url")
    email=request.GET.get("email")
    
    qry="SELECT * FROM deliverboyreg WHERE email IN(SELECT username FROM login WHERE  `status`='pending')"
    c.execute(qry)
    data=c.fetchall()
    
  
    
    if request.POST.get:
        qry1="UPDATE login SET status='"+str(status)+"' WHERE  `username`='"+str(email)+"'"
        c.execute(qry1)
        print(qry)
        print("hai")
        db.commit()
        return render(request,"admin/VerifyDeliveryBoy.html")
    

    return render(request,"admin/VerifyDeliveryBoy.html",{"data":data})

def adminviewBpoys(request):
    qry2="SELECT * FROM deliverboyreg WHERE email IN(SELECT username FROM login WHERE  `status`='approved')"
    c.execute(qry2)
    data=c.fetchall()
    return render(request,"admin/adminviewdelivaryboys.html",{"data":data})

def viewattendence(request):
    email=request.session['email']
    check="SELECT * FROM `attendance` WHERE demail='"+email+"'"
    c.execute(check)
    data=c.fetchall()
    return render(request,"delivary/attendance.html",{"data":data})
def deliveryreg(request):  
        msg=""
        word=""
        data=""
        if request.POST:
            name=request.POST.get("name")
            email=request.POST.get("email")
            address=request.POST.get("address")
            district=request.POST.get("district")
            phoneno=request.POST.get("phoneno")
            password=request.POST.get("password")
            cpassword=request.POST.get("cpassword")
            qry="select usertype,loginid,username from login where username='"+str(email)+"' and password='"+str(password)+"'"
            c.execute(qry)
            data=c.fetchone()
            if data:
                msg="Already Added ."
            else:
                if password==cpassword:
                    qq="select count(*) from deliverboyreg where email='"+str(email)+"'"
                    c.execute(qq)
                    data=c.fetchone()
                    print(qq)
                    print(data)
                    a=data[0]
                    print(a)
                    if int(a)<1:
                        status='Approved'
                        query="insert into deliverboyreg(name,email,address,phoneno,district) values('"+str(name)+"','"+str(email)+"','"+str(address)+"','"+str(phoneno)+"','"+str(district)+"')"
                        print(query)
                        c.execute(query)
                        db.commit()
                        usertype='deliveryBoy'                    
                        qqq="insert into login(username,password,usertype,status) values('"+str(email)+"','"+str(password)+"','"+str(usertype)+"','"+str(status)+"')"
                        c.execute(qqq)
                        db.commit()
                        msg="Account successfully Created"
                        #return render(request,"common/screg.html",{"msg":msg})
                    else:
                        msg="success"
                    # return render(request,"common/screg.html",{"msg":msg})
                else:
                    word="Sorry your password and confirm password are not matching"
                # return HttpResponseRedirect("/index/")
        return render(request,"common/deliveryreg.html",{"msg":msg,"word":word})



def delivaryboyviewbooking(request): 
    c.execute("select userreg.*,booking.*,cart.*,product.* from userreg join booking on userreg.uid=booking.uid join cart on booking.cid=cart.cartid join product on product.pid=cart.pid where booking.status='approved' or booking.status='delivary'")
    data=c.fetchall()
    
    return render(request,"delivary/delivaryviewbookings.html",{"data":data})





def makebill(request): 
    bid=request.GET.get("bid")
    c.execute("select userreg.*,booking.*,cart.*,product.* from userreg join booking on userreg.uid=booking.uid join cart on booking.cid=cart.cartid join product on product.pid=cart.pid where  booking.bookid='"+str(bid)+"'")
    data=c.fetchone()
    print(data)
    
    return render(request,"user/makebill.html",{"i":data})





def delivaryapprovebooking(request):
    did=request.session["did"]
    bid=request.GET.get("bid")
    cid=request.GET.get("cid")
    if request.GET:
        bid=request.GET.get("bid")
        cid=request.GET.get("cid")
        c.execute("select * from booking where booking.status='approved' and bookid='"+str(bid)+"' ")
        data=c.fetchall()
        if data:
            bid=request.GET.get("bid")
            print(bid)
            cid=request.GET.get("cid")
            c.execute("insert into delivaryapprove (bid,delivaryid,status) values('"+str(bid)+"','"+str(did)+"','approve')")
            c.execute("update  booking  set status='delivary' where bookid='"+str(bid)+"'")
            db.commit()
        else:
            c.execute("update  booking  set status='completed' where bookid='"+str(bid)+"'")
            db.commit()
    return HttpResponseRedirect("/delivaryboyviewbooking")


def delivarylogout(request): 
    did=request.session['did']
    import datetime
    time=datetime.datetime.now().time()
    c.execute("select max(sid) from delivaryattendence")
    data=c.fetchone()
    val=data[0]
    c.execute("update  delivaryattendence set logouttime='"+str(time)+"'")
    db.commit()
    return HttpResponseRedirect("/index")

def employeelogout(request): 
    did=request.session['did']
    import datetime
    time=datetime.datetime.now().time()
    c.execute("select max(sid) from staffattendence")
    data=c.fetchone()
    val=data[0]
    c.execute("update  staffattendence set logouttime='"+str(time)+"'")
    db.commit()
    return HttpResponseRedirect("/index")



from django.shortcuts import render
#from medicalshopbilling.settings import EMAIL_HOST_USER

from django.core.mail import send_mail

def forgotpassword(request): 
    msg=""
    if request.POST: 
        uname=request.POST.get("email")
        qry="select * from login where username='"+str(uname)+"' "
        c.execute(qry)
        data=c.fetchone()
        if data:
            password=data[1]
            subject='medizone'
            message="your password is :"+password
            send_mail(subject,message, EMAIL_HOST_USER, [uname], fail_silently = False)
            msg="Check Your Mail"
        else:
            msg="Sorry Not Found"

    return render(request,"common/forgotpassword.html",{"msg":msg})
