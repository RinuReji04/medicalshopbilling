"""medicalshopbilling URL Configuration

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/4.0/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.contrib import admin
from django.urls import path
from billapp import views
urlpatterns = [
    path('admin/', admin.site.urls),
    path('index/',views.index),
    path('',views.index),
    path('adminhome/',views.adminhome),
    path('userhome/',views.userhome),
    path('employeehome/',views.employeehome),
    path('delivaryhome/',views.delivaryhome),
    path('login/',views.login),
    path('userreg/',views.userreg),

######################## ADMIN #################################
    path('adddealers/',views.adddealers),
    path('addemployee/',views.addemployee),
    path('addproduct/',views.addproduct),
    path('addcategory/',views.addcategory),
    path('addrack/',views.addrack),

    path('update_username_password/',views.update_username_password),

    path('adminviewdealers/',views.adminviewdealers),
    path('adminupdatedealers/',views.adminupdatedealers),
    path('admindeletedealers/',views.admindeletedealers),

    path('adminviewproducts/',views.adminviewproducts),
    path('adminupdateproduct/',views.adminupdateproduct),
    path('admindeleteproduct/',views.admindeleteproduct),

    path('adminviewemployee/',views.adminviewemployee),
    path('admindeleteemployee/',views.admindeleteemployee),
    path('adminupdateemployee/',views.adminupdateemployee),
    path('adminviewoutoftockproduct/',views.adminviewoutofstockproducts),
    path('addtooutofstock/',views.addtooutofstock),
    path('adminaddtocart/',views.adminaddtocart),
    path('adminviewcart/',views.adminviewcart),
    path('adminaddtocart/',views.adminaddtocart),
    path('adminviewexpiredproduct/',views.adminviewexpiredproduct),
    path('adminviewfeedback/',views.adminviewfeedback),
    path('adminreplyfeedback/',views.adminreplyfeedback),
    path('adminviewoutofstockproducts/',views.adminviewoutofstockproducts),

    path('adminviewproductforbooking/',views.adminviewproductforbooking),
    path('admindeletefromcart/',views.admindeletefromcart),
    path('adminaddprescription/',views.adminaddprescription),
    path('adminquickview/',views.addtocart),
    path('adminviewsalesreport/',views.adminviewsalesreport),
    path('adminviewbooking/',views.adminviewbooking),
    path('adminviewattendence/',views.adminviewattendence),
    path('adminviewforgotpasswordrequest/',views.adminviewforgotpasswordrequest),
    path('adminadddemand/',views.adminadddemand),
    path('adminnotifydealer/',views.adminnotifydealer),
    path('adminviewdemandedproduct/',views.adminviewdemandedproduct),
    path('adminchangepassword/',views.adminchangepassword),
    path('adminviewdealerbill/',views.adminviewdealerbill),
    path('adminviewoutofstockfornotify/',views.adminviewoutofstockfornotify),
    path('adminviewforgotpasswordrequestfromdealer/',views.adminviewforgotpasswordrequestfromdealer),
    path('adminnotifydealeraboutoutofstock/',views.adminnotifydealeraboutoutofstock),
    path('addtoexpiredproduct/',views.addtoexpiredproduct),
    path('adminviewoutofexpiredproductfornotify/',views.adminviewoutofexpiredproductfornotify),
    path('adminnotifydealeraboutexpiredproduct/',views.adminnotifydealeraboutexpiredproduct),
    path('adminviewdelivaryattendence/',views.adminviewdelivaryattendence),
    path('adminviewBpoys/',views.adminviewBpoys),






######## USER ##########
    path('userviewproducts/',views.userviewproducts),
    path('quickview/',views.addtocart),
    path('addtocart/',views.addtocart),
    path('userviewcart/',views.userviewcart),
    path('deletefromcart/',views.deletefromcart),
    path('addprescription/',views.addprescription),
    path('addfeedback/',views.addfeedback),
    path('useradddemand/',views.useradddemand),
    path('userviewfeedback/',views.userviewfeedback),
    path('userviewbooking/',views.userviewbooking),
    path('makebill/',views.makebill),


#################################################
    path('employeeviewproducts/',views.employeeviewproducts),
    path('employeeupdateproduct/',views.employeeupdateproduct),
    path('employeedeleteproduct/',views.employeedeleteproduct),
    path('employeeviewoutofstockproducts/',views.employeeviewoutofstockproducts),
    path('employeeadddemand/',views.employeeadddemand),
    path('employeeviewproductforbooking/',views.employeeviewproductforbooking),
    path('employeequickview/',views.employeeaddtocart),
    path('employeeviewstatusbooking/',views.employeeviewstatusbooking),
    path('employeeaddtocart/',views.employeeaddtocart),
    path('employeeaddtooutofstock/',views.employeeaddtooutofstock),
    path('employeeviewcart/',views.employeeviewcart),
    path('employeeaddprescription/',views.employeeaddprescription),
    path('employeedeletefromcart/',views.employeedeletefromcart),
    path('employeeapprovebooking/',views.employeeapprovebooking),
    path('employeelogout/',views.employeelogout),



############################ Dealer #######################################

    path('dealeraddbill/',views.dealeraddbill),
    path('dealerhome/',views.dealerhome),
    path('dealerviewdemand/',views.dealerviewdemand),
    path('dealerviewoutofstock/',views.dealerviewoutofstock),
    path('dealerprofile/',views.dealerprofile),
    path('dealerchangepassword/',views.dealerchangepassword),
    path('delivarychangepassword/',views.delivarychangepassword),


    ################## Delivary Boy ###################################

    path('deliveryreg/',views.deliveryreg),
    path('delivaryboyviewbooking/',views.delivaryboyviewbooking),
    path('delivaryapprovebooking/',views.delivaryapprovebooking),
    path('delivarylogout/',views.delivarylogout),

    path('forgotpassword/',views.forgotpassword),


]
