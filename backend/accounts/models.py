from django.db import models

# Create your models here.
from django.contrib.auth.models import AbstractUser
from django.db import models


class User(AbstractUser):

    class Role(models.TextChoices):
        ADMIN = "ADMIN", "Admin"
        TEACHER = "TEACHER", "Teacher"
        STUDENT = "STUDENT", "Student"

    role = models.CharField(
        max_length=20,
        choices=Role.choices,
        default=Role.STUDENT,
    )

    phone = models.CharField(
        max_length=20,
        blank=True,
    )

    created_at = models.DateTimeField(auto_now_add=True)

    updated_at = models.DateTimeField(auto_now=True)

    def __str__(self):
        return self.username


"""
Ye **sabse important step** hai. Isse aaram se samajhte hain.

---

# Sabse pehle: User Model hota kya hai?

Har app me users hote hain.

Jaise:

* Instagram → Users
* Facebook → Users
* Gmail → Users
* YogaOS → Teachers, Students, Admin

Ye saari information database me ek table me store hoti hai.

Default Django me ye table hoti hai:

```text
auth_user
```

Isme fields hoti hain:

```text
id
username
first_name
last_name
email
password
```

---

# Problem kya hai?

Tumhara YogaOS sirf normal users ke liye nahi hai.

Tumhare paas honge:

* Teacher
* Student
* Admin

Aur future me ho sakta hai:

* Experience
* Bio
* Yoga Style
* Certifications
* Profile Photo
* Aadhaar Verification

Default User me ye sab nahi hai.

Agar baad me add karna chaho...

😓 Bahut mushkil migration karni padti hai.

Isliye professional developers **starting se hi Custom User Model** banate hain.

---

# Is code me kya ho raha hai?

## 1.

```python
from django.contrib.auth.models import AbstractUser
```

Ye Django ka default User hai.

Hum ise copy nahi kar rahe.

Hum ise **inherit** kar rahe hain.

Matlab:

> "Django wale saare features mujhe de do, aur main apne bhi add karunga."

---

## 2.

```python
class User(AbstractUser):
```

Ab hum apna khud ka User bana rahe hain.

Isme pehle se milta hai:

✅ username

✅ password

✅ email

✅ first_name

✅ last_name

Aur hum extra fields add karenge.

---

## 3.

```python
class Role(models.TextChoices):
```

Ye Roles define kar raha hai.

```python
ADMIN
TEACHER
STUDENT
```

Database me value hogi:

```text
ADMIN
```

User ko dikhega:

```text
Admin
```

---

## 4.

```python
role = models.CharField(...)
```

Ye database me column banayega.

Example:

| Username | Role    |
| -------- | ------- |
| darshita | Teacher |
| raj      | Student |
| admin    | Admin   |

Ab hume alag table banane ki zarurat nahi.

---

## 5.

```python
phone = models.CharField(...)
```

Ye phone number store karega.

Example:

| Username | Phone      |
| -------- | ---------- |
| Darshita | 9876543210 |

---

## 6.

```python
created_at
```

Automatically save karega

```text
30 July 2026
8:20 PM
```

Jab user account bana.

---

## 7.

```python
updated_at
```

Jab bhi profile update hogi

Automatically update ho jayega.

---

## 8.

```python
def __str__(self):
    return self.username
```

Ye sirf admin panel ke liye hai.

Agar ye nahi likho

Admin me dikhega

```text
User object (5)
```

Agar likh do

```text
darshita
```

---

# Database me final table kuch aisi dikhegi

| id | username | email                                 | password | role    | phone | created_at |
| -- | -------- | ------------------------------------- | -------- | ------- | ----- | ---------- |
| 1  | darshita | [abc@gmail.com](mailto:abc@gmail.com) | ******   | Teacher | 98765 | 30 Jul     |

---

# ⚠️ Ek bahut important step

Custom User Model banane ke baad `settings.py` me ye line **zarur** add karni hoti hai:

```python
AUTH_USER_MODEL = "accounts.User"
```

Ye Django ko batata hai:

> "Default `auth.User` use mat karo. Ab se `accounts.User` hi use karna."

⚠️ Is line ko **migration (`python manage.py migrate`) chalane se pehle** add karna chahiye. Baad me badalna kaafi mushkil ho sakta hai.

---

## Kya ye YogaOS ke liye best hai?

**Haan.** Ye professional aur scalable approach hai. Aage chal kar jab hum Teacher, Student aur Admin ke alag dashboards, permissions aur features banayenge, tab ye custom user model bahut kaam aayega.

"""