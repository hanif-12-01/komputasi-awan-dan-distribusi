"""Smoke test for running local server; resets by restarting the server."""
import urllib.request,urllib.error,json,datetime
BASE='http://127.0.0.1:8000/api/'
def call(path,method='GET',body=None,token='',expect=200):
 req=urllib.request.Request(BASE+path,data=json.dumps(body).encode() if body is not None else None,method=method,headers={'Authorization':'Bearer '+token,'Content-Type':'application/json'})
 try:r=urllib.request.urlopen(req)
 except urllib.error.HTTPError as e:r=e
 assert r.code==expect,(path,r.code,r.read());v=json.load(r);print(f'{method:6} /api/{path} -> {r.code} PASS');return v
p=call('auth/login','POST',{'email':'petugas@labloan.test','password':'demo123'})['token'];u=call('auth/login','POST',{'email':'nadia@example.com','password':'demo123'})['token']
call('alat',token=u);call('peminjam',token=u,expect=403);call('peminjaman',token=u);call('laporan',token=p)
a=call('alat','POST',{'nama':'Oscilloscope','kategori':'Elektronik','kondisi':'Baik'},p,201)['id'];call('alat/'+a,'PATCH',{'nama':'Oscilloscope demo'},p);call('alat/'+a,'DELETE',token=p)
m=call('peminjam','POST',{'nim':'DEMO2','nama':'Mahasiswa Demo','email':'demo2@example.com'},p,201)['id'];call('peminjam/'+m,'PATCH',{'nama':'Demo 2'},p);call('peminjam/'+m,'DELETE',token=p)
due=(datetime.date.today()+datetime.timedelta(days=3)).isoformat();b={'alat_id':'A02','peminjam_id':'invalid','tgl_jatuh_tempo':due};t=call('peminjaman','POST',b,u,201);assert t['peminjam_id']=='U01';call('peminjaman','POST',b,u,400);call('peminjaman/'+t['id'],'DELETE',token=p,expect=400);call('peminjaman/'+t['id'],'PATCH',{'tgl_kembali':datetime.date.today().isoformat()},p);call('peminjaman/'+t['id'],'DELETE',token=p);call('alat/A01','DELETE',token=p,expect=400);call('auth/logout','POST',token=u);call('alat',token=u,expect=401)
