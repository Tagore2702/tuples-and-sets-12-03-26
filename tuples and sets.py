Python 3.13.4 (tags/v3.13.4:8a526ec, Jun  3 2025, 17:46:04) [MSC v.1943 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
>>> #tuple()
>>> a=(2,4.5,"c",7+9j,True,False)
>>> print(a)
(2, 4.5, 'c', (7+9j), True, False)
>>> type(a)
<class 'tuple'>
>>> len(a)
6
>>> a.index(True)
4
>>> a.count()
Traceback (most recent call last):
  File "<pyshell#6>", line 1, in <module>
    a.count()
TypeError: tuple.count() takes exactly one argument (0 given)
>>> a.count(4)
0
>>> #sets{}
>>> a={2,5.7,"munna",6+9j,True,False}
>>> print(a)
{False, True, 2, (6+9j), 5.7, 'munna'}
>>> b={5,7,8,4,5,6,0}
>>> print(b)
{0, 4, 5, 6, 7, 8}
>>> a={1,2,3,4,5,6,}
>>> b={4,5,6}
>>> a.add(20)
>>> a
{1, 2, 3, 4, 5, 6, 20}
>>> a.issubset(b)
False
>>> b.issubset(a)
True
>>> a={3,4,5,6,7,8}
>>> b={1,2,3,4,5}
>>> a.issuperset(b)
False
>>> b.issuperset(a)
False
>>> a={1,2,3,4,5,6,7}
b={5,6,7}
a.issuperset(b)
True
#union
a={1,2,3,4,5,6}
b={4,5,6,7,8,9}
a.union(b)
{1, 2, 3, 4, 5, 6, 7, 8, 9}
#intersection
a={1,2,3,4,5,6,7}
b={5,6,7,8,9,10}
a.intersection(b)
{5, 6, 7}
a={1,2,3,4,5,6,7}
b={6,7,8,9,10,11,12}
a.difference(b)
{1, 2, 3, 4, 5}
b.difference(a)
{8, 9, 10, 11, 12}
#update
a={8,9,10,11,12,13}
b={1,2,3,4,5,6,7,8}
a.update(b)
a
{1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13}
b.update(a)
b
{1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12, 13}
a={4,5,6,7,8,9}
b={1,2,3,4,5,6}
a.intersection_update(b)
a
{4, 5, 6}
b.intersection_update(a)
b
{4, 5, 6}
a={2,3,4,5,6,7}
b={1,2,3,4,5,6,7,8,9}
a.difference_update(b)
a
set()
b.difference_update(a)
b
{1, 2, 3, 4, 5, 6, 7, 8, 9}
a={3,4,5,6,7,8,9,10}
b={1,2,3,4,5,6,11,12}
a.difference_update(b)
a
{7, 8, 9, 10}
b.difference_update(a)
b
{1, 2, 3, 4, 5, 6, 11, 12}
a={3,4,5,6,7,8}
b={1,2,3,4,5,6,7}
a.symmetric_difference(b)
{1, 2, 8}
b.symmetric_difference(a)
{1, 2, 8}
a={10,20,30,40,50,60}
b={30,40,50,60,70,80,90}
a.symmetric_difference_update(b)
a
{70, 10, 80, 20, 90}
b.symmetric_difference_update(a)
b
{40, 10, 50, 20, 60, 30}
#pop()
a={1,2,3,4,5,6,7}
b={3,4,5,6,7,8,9}
a.pop()
1
a.remove(5)
a
{2, 3, 4, 6, 7}
#clear&copy
a={1,2,3,4,5,6}
a.copy()
{1, 2, 3, 4, 5, 6}
a.clear()
a
set()
b=set()
b.add(30)
b
{30}
#disjoint
a={1,2}
b={2,1}
a.isdisjoint(b)
False
a={1,2,3}
b={7,8,9}
a.isdisjoint(b)
True
