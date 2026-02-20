Python 3.14.0 (tags/v3.14.0:ebf955d, Oct  7 2025, 10:15:03) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#indexing
a="vijayawada"
a[3]
'a'
a[5]
'a'
a[0]
'v'
>>> a[0]+a[1]+a[2]+a[3]+a[4]+a[5]
'vijaya'
>>> a="i am in class"
>>> a[8]+a[9]+a[10]+a[11]+a[12]
'class'
>>> a[2]+a[3]
'am'
>>> a[5]+a[6]
'in'
>>> a[1]
' '
>>> a[4]
' '
>>> a[7]
' '
>>> a[1]+a[4]+a[7]
'   '
>>> #task
>>> a="i love python"
>>> a[2]+a[3]+a[4]+a[5]
'love'
>>> a[7]+a[8]+a[9]+a[10]+a[11]+a[12]
'python'
>>> b="time is very precious"
>>> a[13]+a[13]+a[14]+a[15]+a[16]+a[17]+a[18]+a[19]+a[20]
Traceback (most recent call last):
  File "<pyshell#19>", line 1, in <module>
    a[13]+a[13]+a[14]+a[15]+a[16]+a[17]+a[18]+a[19]+a[20]
IndexError: string index out of range
>>> a[13]+a[14]+a[15]+a[16]+a[17]+a[18]+a[19]+a[20]
Traceback (most recent call last):
  File "<pyshell#20>", line 1, in <module>
    a[13]+a[14]+a[15]+a[16]+a[17]+a[18]+a[19]+a[20]
IndexError: string index out of range
>>> b[13]+b[14]+b[15]+b[16]+b[17]+b[18]+b[19]+b[20]
'precious'
>>> b[8]+b[9]+b[10]+b[11]
'very'
>>> b[0]+b[1]+b[2]+b[3]
'time'
