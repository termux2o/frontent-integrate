from django.shortcuts import render

# Create your views here.
from django.core.paginator import Paginator

from django.contrib.auth.models import User

from django.contrib.auth import authenticate

from django.views.decorators.csrf import csrf_exempt
from django.http import JsonResponse,HttpResponse

from rest_framework.decorators import api_view,permission_classes

from rest_framework.permissions import IsAuthenticated
from rest_framework_simplejwt.tokens import AccessToken


# @csrf_exempt
# @api_view(["POST"])
# def create_user(request):
#     user=request.data.get("username")
#     email=request.data.get("email")
#     password=request.data.get("password")
#     user_object=User.objects.create_user(username=user,email=email,password=password)
#     if user_object:
#         token=AccessToken.for_user(user_object)
#         return JsonResponse(
#             {
#                 "created":f"{user_object.username}","token":str(token)
#             },status=201
#         )
#     else:
#         return JsonResponse(
#             {
#                 "Message":f"USer {user} Already Exists"
#             },status=401
#         )
        
# @api_view(["POST"])
# def authenticate_user(request):
#     user=request.data.get("username")
#     passw=request.data.get("password")
#     response= authenticate(username=user,password=passw)
#     if response is None:
#         return JsonResponse(
#             {
#                 "Message":f"Wrong Credentials"
#             },status=401
#         )
#     else:
#         token=AccessToken.for_user(response)
#         return JsonResponse(
#             {
#                 "Message":"Login success","token":str(token)
#             },status=200
#         )

# def set_cookie(request):
#     response=HttpResponse("creating Cokkies")
#     response.set_cookie("key","value")
    
#     return HttpResponse(
#         {
#             "response":response
#         },status=200
    
#     )
# def get_cokkie(request):
#     cookie=request.COOKIES.get("key")
#     return JsonResponse(
#         {"message":f"Hello{cookie}"},status=200
        
#     )

# def set_Session(request):
#     request.session["key"]="value"
# def get_Session(request):
#     user=request.session.get("key")
#     return user


# @csrf_exempt
# @api_view(["POST"])
# def get_users(request):
#     email=request.data.get("email")
#     all_users=User.objects.filter(email=email)
#     pg_obj=Paginator(all_users,2)
#     page_records=pg_obj.get_page(2)
#     records_l=[]
#     for r in page_records:
#         d={}
#         d["user"]=r.username
#         d["email"]=r.email
#         records_l.append(d)
#     return JsonResponse(
#         {"data":records_l},status=200
#     )


# @api_view(["PUT"])
# def update_email(request):
#     user=request.data.get("user")
#     updated_user=User.objects.get(username=user)
#     updated_user.email="ak2467@gmail.com"
#     updated_user.save()
    
#     return JsonResponse(
#         {"data":"Updated"},status=200
#     )


# @api_view(["DELETE"])
# def delete_user(request):
#     user=request.data.get("user")
#     updated_user=User.objects.get(username=user).delete()
#     return JsonResponse(
#         {"data":"deleted"},status=200
#     )

from pymongo import MongoClient
from django.contrib.auth.hashers import make_password,check_password



client=MongoClient("mongodb://localhost:27017")
db=client["test"]

collection=db["users"]
@csrf_exempt
@api_view(["POST"])
def create_user(request):
    try:
        user=request.data.get("username")
        email=request.data.get("email")
        password=request.data.get("password")
        user_check=collection.find_one({"username":user})
        if user_check:
            return JsonResponse(
            {
                "Error":"user exist"
            },status=401
        )
        collection.insert_one({"email":email,"username":user,"password":make_password(password)})
        
        return JsonResponse(
                {
                    "created":f"{user}"
                },status=201
            )
    except Exception as e:
        return JsonResponse(
            {
                "Error":f"USer {str(e)}"
            },status=401
        )
        
@api_view(["POST"])
def authenticate_user(request):
    user=request.data.get("username")
    passw=request.data.get("password")
    response=collection.find_one({"username":user})
    if response is None:
        return JsonResponse(
            {
                "Message":f"Wrong Credentials"
            },status=401
        )
    else:
        response_pass=check_password(passw,response["password"])
        if response_pass:
                
            return JsonResponse(
                {
                    "Message":"Login success"
                },status=200
            )
        else:
            return JsonResponse(
                {
                    "Message":"WRong Password"
                },status=401
            )
            
def set_cookie(request):
    response=HttpResponse("creating Cokkies")
    response.set_cookie("key","value")
    
    return HttpResponse(
        {
            "response":response
        },status=200
    
    )
def get_cokkie(request):
    cookie=request.COOKIES.get("key")
    return JsonResponse(
        {"message":f"Hello{cookie}"},status=200
        
    )

def set_Session(request):
    request.session["key"]="value"
def get_Session(request):
    user=request.session.get("key")
    return user


@csrf_exempt
@api_view(["POST"])
def get_users(request):
    email=request.data.get("email")
    page=1
    limit=2
    skip=(page-1)*limit
    all_users=collection.find({"email":email}).skip(skip).limit(limit)
    
    records_l=[]
    for r in all_users:
        d={}
        d["user"]=r["username"]
        d["email"]=r["email"]
        records_l.append(d)
    return JsonResponse(
        {"data":records_l},status=200
    )


@api_view(["PUT"])
def update_email(request):
    user=request.data.get("user")
    user_obj=collection.update_one({"user":user},{"$set":{"email":"ak2367@gmail.cm"}})
    return JsonResponse(
        {"data":"Updated"},status=200
    )


@api_view(["DELETE"])
def delete_user(request):
    user=request.data.get("user")
    updated_user=collection.delete_one({"user":user})
    return JsonResponse(
        {"data":"deleted"},status=200
    )

