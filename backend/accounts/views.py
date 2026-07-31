from django.shortcuts import render

# Create your views here.
from django.contrib.auth import get_user_model
from rest_framework import generics
from rest_framework.permissions import AllowAny, IsAuthenticated

from .serializers import RegisterSerializer, UserSerializer

User = get_user_model()


class StudentRegisterView(generics.CreateAPIView):
    serializer_class = RegisterSerializer
    permission_classes = [AllowAny]

    def get_serializer_context(self):
        context = super().get_serializer_context()
        context["role"] = User.Role.STUDENT
        return context


class TeacherRegisterView(generics.CreateAPIView):
    serializer_class = RegisterSerializer
    permission_classes = [AllowAny]

    def get_serializer_context(self):
        context = super().get_serializer_context()
        context["role"] = User.Role.TEACHER
        return context


class MeView(generics.RetrieveAPIView):
    serializer_class = UserSerializer
    permission_classes = [IsAuthenticated]

    def get_object(self):
        return self.request.user

"""
Aur isi wajah se confusion ho raha hai. 😊

Tum seedha **DRF (Django REST Framework)** ke code par aa gayi ho, jabki foundation clear nahi hai.

Main ab bilkul **0 knowledge** maan kar samjhata hoon.

---

# Sabse pehle ye samjho

Website me 2 parts hote hain.

## Frontend

Jo user dekhta hai.

Example:

* Login Form
* Register Button
* Dashboard

Ye React banata hai.

---

## Backend

Jo user ko nahi dikhta.

Iska kaam:

* Data save karna
* Data nikalna
* Login check karna
* Database se baat karna

Ye Django karta hai.

---

# Ab React aur Django baat kaise karte hain?

Maan lo React bolta hai

> "Mujhe user register karna hai."

Wo Django ko message bhejta hai.

Ye message hota hai

```http
POST /register
```

Aur saath me data

```json
{
  "username": "darshita",
  "email": "abc@gmail.com",
  "password": "12345678"
}
```

Ab ye request Django ke kis part ke paas jayegi?

👉 **View**

Isliye View ko "entry gate" bhi bol sakte hain.

```
React
   │
   ▼
View
```

---

# View fir kya karti hai?

View khud database me data save nahi karti.

Wo Serializer ko bolti hai:

> "Ye data check karo."

```
React
   │
   ▼
View
   │
   ▼
Serializer
```

---

# Serializer kya karta hai?

Serializer check karta hai:

* Username diya?
* Password 8 characters ka hai?
* Email valid hai?

Agar sab sahi hai to...

Serializer Model ko bolta hai

> "User bana do."

```
React
   │
   ▼
View
   │
   ▼
Serializer
   │
   ▼
Model
```

---

# Model kya karta hai?

Model database me data save karta hai.

```
Database

Username : darshita
Email    : abc@gmail.com
Password : ###### (hashed)
```

---

# Pura flow

```
React
   │
   ▼
View
   │
   ▼
Serializer
   │
   ▼
Model
   │
   ▼
Database
```

Ye DRF ka sabse important flow hai.

---

# Ab tumhare code par aate hain

```python
class RegisterView(generics.CreateAPIView):
```

Iska matlab sirf itna hai:

> **Ye View naya user banane ke liye hai.**

Bas.

---

```python
serializer_class = RegisterSerializer
```

Matlab:

> Jab koi register kare, to **RegisterSerializer** use karo.

---

```python
permission_classes = [AllowAny]
```

Matlab:

> Register API ko koi bhi use kar sakta hai.

Kyuki jisne account hi nahi banaya, usse login kaise karvaoge?

---

# Dusri View

```python
class MeView(generics.RetrieveAPIView):
```

Ye registration ke liye nahi hai.

Ye sirf current logged-in user ki profile dikhane ke liye hai.

Example:

```
GET /me
```

Response:

```json
{
    "username": "darshita",
    "email": "abc@gmail.com"
}
```

---

```python
permission_classes = [IsAuthenticated]
```

Matlab:

> Sirf login user hi apni profile dekh sakta hai.

---

```python
def get_object(self):
    return self.request.user
```

Matlab:

> "Jo user abhi login hai, usi ka data return karo."

---

# Lekin ek aur cheez...

Main notice kar raha hoon ki jis tutorial ko tum follow kar rahi ho, wo **DRF ka basic explain kiye bina seedha code likhwa raha hai**.

Mere hisaab se agar tum aise hi follow karogi, to aage aur confusion hoga.

### Main suggest karunga ki hum pehle sirf **30–40 minutes** me DRF ki foundation bana lein:

1. ✅ API kya hoti hai?
2. ✅ Request aur Response
3. ✅ URL
4. ✅ View
5. ✅ Serializer
6. ✅ Model
7. ✅ Generic Views (`CreateAPIView`, `RetrieveAPIView`, etc.)
8. ✅ Authentication
9. ✅ Permissions

Uske baad jab hum YogaOS ka code dekhenge, tumhe har line ka reason samajh aa jayega—sirf syntax nahi.

Mujhe lagta hai ye approach tumhare learning style ke liye zyada effective rahega.

"""

"""
Perfect! 😄 Ab tum foundation samajh gayi ho. Chalo **ek level upar** chalte hain aur dekhte hain **DRF ke andar actually hota kya hai**.

---

# Humne likha

```python
class RegisterView(generics.CreateAPIView):
    serializer_class = RegisterSerializer
```

Tumne sirf 2 lines likhi.

Question:

**Bas 2 lines se registration kaise ho gaya?**

Kyunki `CreateAPIView` ke andar pehle se bahut saara code likha hua hai.

Socho internally ye kuch aisa karta hai:

```python
class CreateAPIView:

    def post(self, request):

        serializer = RegisterSerializer(data=request.data)

        if serializer.is_valid():
            serializer.save()
            return Response(serializer.data)

        return Response(serializer.errors)
```

Ye actual code nahi hai, **sirf concept samajhne ke liye** hai.

Isliye hume ye sab manually nahi likhna pada.

---

# Ab ek aur level upar

`CreateAPIView` bhi akela nahi hai.

Wo bhi dusri classes se bana hai.

```text
APIView
    ↑
GenericAPIView
    ↑
CreateAPIView
```

Matlab:

* **APIView** → Request aur Response handle karna sikhata hai.
* **GenericAPIView** → Serializer, Queryset jaise common features deta hai.
* **CreateAPIView** → Create (POST) ki functionality add karta hai.

Inheritance ka use ho raha hai.

---

# Ab dekho request ka journey

React ne bheja:

```http
POST /register
```

Body:

```json
{
  "username": "darshita",
  "password": "12345678"
}
```

Ab backend me kya hota hai?

```
Step 1
URL dekhta hai

/register
```

↓

```
Step 2
Ye URL RegisterView ko call karta hai
```

↓

```
Step 3
RegisterView ke paas request aati hai
```

↓

```
Step 4
CreateAPIView bolta hai
Serializer banao
```

↓

```
RegisterSerializer(data=request.data)
```

↓

```
Step 5
Validation
```

↓

```
Step 6
serializer.save()
```

↓

```
Step 7
create() method call hoti hai
```

↓

```
User.save()
```

↓

```
Database
```

↓

```
Response
```

---

# Ab tumhare `create()` ka role samjho

Tumne serializer me likha tha:

```python
def create(self, validated_data):
    password = validated_data.pop("password")

    user = User(**validated_data)
    user.set_password(password)
    user.save()

    return user
```

Question:

**Ye function kisne call kiya?**

Tumne?

❌ Nahi.

View ne?

❌ Directly nahi.

To kisne?

👉 **`serializer.save()`**

Flow dekho:

```
RegisterView

↓

serializer.save()

↓

create()

↓

user.save()
```

---

# Ab `serializer_class` kyun likhte hain?

Tumne likha:

```python
serializer_class = RegisterSerializer
```

Ye line DRF ko batati hai:

> "Jab bhi is View ko serializer chahiye, RegisterSerializer use karna."

Agar ye line hata do:

```python
class RegisterView(CreateAPIView):
    pass
```

To DRF confuse ho jayega.

Wo bolega:

> "Mujhe kaunsa serializer use karna hai?"

Isliye ye line compulsory hai.

---

# Ab `permission_classes` ka actual kaam

Tumne likha:

```python
permission_classes = [AllowAny]
```

Request aate hi sabse pehle DRF check karta hai:

```
Kya is user ko API use karne ki permission hai?
```

Agar:

```
AllowAny
```

To request aage badhegi.

Agar:

```
IsAuthenticated
```

To DRF pehle check karega:

```
Token hai?
```

↓

Yes

↓

View chalegi.

Nahi

↓

401 Unauthorized.

Matlab permission check **serializer se pehle** hota hai.

Flow:

```
Request

↓

Permission Check

↓

View

↓

Serializer

↓

Database
```

---

# Ab `MeView` ka secret

Tumne likha:

```python
def get_object(self):
    return self.request.user
```

Question:

Ye `request.user` aaya kahan se?

Tumne to kahin set hi nahi kiya.

Answer:

Jab request aati hai, DRF authentication class chalata hai.

```
Authorization:
Bearer xxxxx
```

↓

JWT Token verify

↓

Database me user dhundo

↓

Mil gaya

↓

`request.user = Darshita`

Ab View me bas:

```python
return self.request.user
```

Aur profile mil gayi.

---

# Actual Architecture

```
React
   │
   ▼
URL
   │
   ▼
View
   │
   ▼
Permission Check
   │
   ▼
Authentication
   │
   ▼
Serializer
   │
   ▼
Model
   │
   ▼
Database
   │
   ▼
JSON Response
```

---

# 🧠 Senior Developer Thinking

Ek senior developer sirf itna nahi sochta:

> "RegisterView ban gayi."

Wo ye sochta hai:

* URL request ko View tak laata hai.
* View decide karti hai kis serializer ko use karna hai.
* Serializer data validate karta hai.
* `serializer.save()` model ka `create()` chalata hai.
* Model database me save karta hai.
* Response JSON me wapas frontend ko milta hai.

Is poore flow ko samajh lena hi DRF ki asli understanding hai.

---

## 📌 Agla Level (jo bahut important hai)

Ab tumhare liye next concept hona chahiye:

**`APIView → GenericAPIView → Mixins → Generic Views (CreateAPIView, RetrieveAPIView, etc.)`**

Ye samajh aa gaya to tum DRF ki almost har generic view ko khud derive kar paogi aur interviews me confidently explain bhi kar paogi.

"""

"""

"""