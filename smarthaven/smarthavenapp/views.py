import datetime

from django.shortcuts import render

from smarthavenapp.serilaisers import *
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status
# Create your views here.


from rest_framework.parsers import MultiPartParser, FormParser, JSONParser






class userregistrationapi(APIView):
    def post(self,request):
        user_serial=usertableserializers(data=request.data)
        login_serial=logintableseriliazers(data=request.data)
        data_valid=user_serial.is_valid()
        login_valid=login_serial.is_valid()
        if data_valid and login_valid:
            login_profile=login_serial.save(usertype='user')
            user_serial.save(LOGIN_ID=login_profile)
            return Response(user_serial.data,status=status.HTTP_201_CREATED)
        return Response({'loginerror':login_serial.errors if not login_valid else None,'usererror':user_serial.errors if not data_valid else None},status=status.HTTP_400_BAD_REQUEST)
class userloginapi(APIView):
     def post(self,request):
                 response_dict={}
                 username=request.data.get('username')
                 password=request.data.get('password')
                 if not username or not password:
                     response_dict['message']='failed'
                     return Response(response_dict,status=status.HTTP_400_BAD_REQUEST)
                 t_user=logintable.objects.filter(username=username,password=password).first()
                 if not t_user:
                     response_dict['message']='failed'
                     return Response(response_dict,status=status.HTTP_401_UNAUTHORIZED)
                 else:
                     response_dict['message']='success'
                     response_dict['login_id']=t_user.id
                     return Response(response_dict,status=status.HTTP_201_CREATED)
     
class userprofileapi(APIView):
   

    def get(self, request, login_id):
        login = logintable.objects.filter(
            id=login_id,
            usertype='user'
        ).first()

        if not login:
            return Response(
                {'message': 'User not found'},
                status=status.HTTP_404_NOT_FOUND
            )

        user = usertable.objects.filter(
            LOGIN_ID=login
        ).first()

        if not user:
            return Response(
                {'message': 'Profile not found'},
                status=status.HTTP_404_NOT_FOUND
            )

        data = {
            'user_id': user.user_id,
            'name': user.name,
            'address': user.address,
            'phone': user.phone,
            'email': user.email,
        }

        return Response(data, status=status.HTTP_200_OK)
    

    def put(self, request, login_id):
    
            login = logintable.objects.filter(
                id=login_id,
                usertype='user'
            ).first()
    
            if not login:
                return Response(
                    {'message': 'user not found'},
                    
                    status=status.HTTP_404_NOT_FOUND
                )
    
            user = usertable.objects.filter(LOGIN_ID=login).first()
    
            if not user:
                return Response(
                    {'message': 'Profile not found'},
                    status=status.HTTP_404_NOT_FOUND
                )
    
            serializer = usertableserializers(
                user,
                data=request.data,
                partial=True
            )
    
            if serializer.is_valid():
                serializer.save()
    
                return Response({
                    'message': 'profile updated successfully',
                    'user': serializer.data
                }, status=status.HTTP_200_OK)
    
            return Response({
                'message': 'update failed',
                'errors': serializer.errors
            }, status=status.HTTP_400_BAD_REQUEST)




class managefriendapi(APIView):

    parser_classes = [MultiPartParser, FormParser, JSONParser]

    # ---------------- VIEW FRIENDS ----------------

    def get(self, request, login_id):

        login = logintable.objects.filter(
            id=login_id,
            usertype='user'
        ).first()

        if not login:
            return Response(
                {'message': 'Login not found'},
                status=status.HTTP_404_NOT_FOUND
            )

        user = usertable.objects.filter(
            LOGIN_ID=login
        ).first()

        if not user:
            return Response(
                {'message': 'User profile not found'},
                status=status.HTTP_404_NOT_FOUND
            )

        friends = friendtable.objects.filter(
            USER_ID=user
        ).order_by('-id')

        serializer = friendtableserializers(
            friends,
            many=True,
            context={'request': request}
        )

        return Response(
            serializer.data,
            status=status.HTTP_200_OK
        )

    # ---------------- ADD FRIEND ----------------

    def post(self, request, login_id):

        login = logintable.objects.filter(
            id=login_id,
            usertype='user'
        ).first()

        if not login:
            return Response(
                {'message': 'Login not found'},
                status=status.HTTP_404_NOT_FOUND
            )

        user = usertable.objects.filter(
            LOGIN_ID=login
        ).first()

        if not user:
            return Response(
                {'message': 'User profile not found'},
                status=status.HTTP_404_NOT_FOUND
            )

        serializer = friendtableserializers(
            data=request.data,
            context={'request': request}
        )

        if serializer.is_valid():

            serializer.save(
                USER_ID=user,
                date=datetime.date.today()
            )

            return Response(
                {
                    'message': 'Friend added successfully',
                    'friend': serializer.data
                },
                status=status.HTTP_201_CREATED
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

    # ---------------- EDIT FRIEND ----------------

    def put(self, request, login_id, friend_id):

        login = logintable.objects.filter(
            id=login_id,
            usertype='user'
        ).first()

        if not login:
            return Response(
                {'message': 'Login not found'},
                status=status.HTTP_404_NOT_FOUND
            )

        user = usertable.objects.filter(
            LOGIN_ID=login
        ).first()

        if not user:
            return Response(
                {'message': 'User profile not found'},
                status=status.HTTP_404_NOT_FOUND
            )

        friend = friendtable.objects.filter(
            id=friend_id,
            USER_ID=user
        ).first()

        if not friend:
            return Response(
                {'message': 'Friend not found'},
                status=status.HTTP_404_NOT_FOUND
            )

        serializer = friendtableserializers(
            friend,
            data=request.data,
            partial=True,
            context={'request': request}
        )

        if serializer.is_valid():

            serializer.save()

            return Response(
                {
                    'message': 'Friend updated successfully',
                    'friend': serializer.data
                },
                status=status.HTTP_200_OK
            )

        return Response(
            serializer.errors,
            status=status.HTTP_400_BAD_REQUEST
        )

    # ---------------- DELETE FRIEND ----------------

    def delete(self, request, login_id, friend_id):

        login = logintable.objects.filter(
            id=login_id,
            usertype='user'
        ).first()

        if not login:
            return Response(
                {'message': 'Login not found'},
                status=status.HTTP_404_NOT_FOUND
            )

        user = usertable.objects.filter(
            LOGIN_ID=login
        ).first()

        if not user:
            return Response(
                {'message': 'User profile not found'},
                status=status.HTTP_404_NOT_FOUND
            )

        friend = friendtable.objects.filter(
            id=friend_id,
            USER_ID=user
        ).first()

        if not friend:
            return Response(
                {'message': 'Friend not found'},
                status=status.HTTP_404_NOT_FOUND
            )

        friend.delete()

        return Response(
            {'message': 'Friend deleted successfully'},
            status=status.HTTP_200_OK
        )                  

            
                
                     
           
                


        
     
               
          
                    
               
                    
          