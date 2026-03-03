Python 3.11.4 (tags/v3.11.4:d2340ef, Jun  7 2023, 05:45:37) [MSC v.1934 64 bit (AMD64)] on win32
Type "help", "copyright", "credits" or "license()" for more information.
>>> a=3
>>> type(a)
<class 'int'>
>>> a=0.2
>>> type(a)
<class 'float'>
>>> a="asds"
>>> type(a)
<class 'str'>
>>> r=4+4j
>>> type(r)
<class 'complex'>
>>> o=True
>>> type(o)
<class 'bool'>
>>> o=true
Traceback (most recent call last):
  File "<pyshell#10>", line 1, in <module>
    o=true
NameError: name 'true' is not defined. Did you mean: 'True'?
>>> o=False
>>> type(o)
<class 'bool'>
