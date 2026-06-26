Python 3.14.4 (tags/v3.14.4:23116f9, Apr  7 2026, 14:10:54) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
>>> #Datatype Convertion
>>> #int
>>> int(9)
9
>>> int(7.5)
7
>>> int("python")
Traceback (most recent call last):
  File "<pyshell#4>", line 1, in <module>
    int("python")
ValueError: invalid literal for int() with base 10: 'python'
>>> int(3+8j)
Traceback (most recent call last):
  File "<pyshell#5>", line 1, in <module>
    int(3+8j)
TypeError: int() argument must be a string, a bytes-like object or a real number, not 'complex'
>>> int(True)
1
>>> int(False)
0
>>> #Float
>>> float(4.5)
4.5
>>> float(5)
5.0
>>> float("codegnan")
Traceback (most recent call last):
  File "<pyshell#11>", line 1, in <module>
    float("codegnan")
ValueError: could not convert string to float: 'codegnan'
>>> float(7+8j)
Traceback (most recent call last):
  File "<pyshell#12>", line 1, in <module>
    float(7+8j)
TypeError: float() argument must be a string or a real number, not 'complex'
>>> float(True)
1.0
>>> float(False)
0.0
>>> #srtings
>>> str("rajesh")
'rajesh'
>>> str('rajesh')
'rajesh'
>>> str(1)
'1'
str(2.3)
'2.3'
str(7+9j)
'(7+9j)'
#complex
complex(9+8j)
(9+8j)
complex("Rajesh)
        
SyntaxError: unterminated string literal (detected at line 1)
complex('rajesh')
        
Traceback (most recent call last):
  File "<pyshell#24>", line 1, in <module>
    complex('rajesh')
ValueError: complex() arg is a malformed string
complex(True)
        
(1+0j)
complex(False)
        
0j
complex(3)
        
(3+0j)
complex(3.2)
        
(3.2+0j)
#bool
        
bool(9)
        
True
bool("rajesh")
        
True
bool(7+8j)
        
True
bool(True)
        
True
bool(False)
        
False
bool(0)
        
False
bool(4.3)
        
True
