import datetime as dt, secrets, threading
D={'alat':{'A01':dict(nama='Multimeter',kategori='Elektronik',kondisi='Baik'),'A02':dict(nama='Multimeter',kategori='Elektronik',kondisi='Baik')},'peminjam':{'U01':dict(nim='1301230001',nama='Nadia',email='nadia@example.com')},'peminjaman':{'T001':dict(alat_id='A01',peminjam_id='U01',tgl_pinjam='2026-11-17',tgl_jatuh_tempo='2026-11-20',tgl_kembali=None)}}
S={}; lock=threading.RLock(); today=lambda:dt.date.today().isoformat()
def status(i):return 'Dipinjam' if any(t['alat_id']==i and not t['tgl_kembali'] for t in D['peminjaman'].values()) else ('Tersedia' if D['alat'][i]['kondisi']=='Baik' else 'Tidak layak')
def row(e,i,v):
 r=dict(id=i,**v)
 if e=='alat':r['status']=status(i)
 if e=='peminjaman':r.update(alat=D['alat'][v['alat_id']]['nama'],peminjam=D['peminjam'][v['peminjam_id']]['nama'],status='Dikembalikan' if v['tgl_kembali'] else ('Terlambat' if v['tgl_jatuh_tempo']<today() else 'Aktif'))
 return r
def dispatch(m,path,b,token):
 with lock:
  try:return route(m,path,b,token)
  except (ValueError,KeyError,TypeError) as x:return 400,{'error':str(x)}
def route(m,path,b,token):
 if path=='health':return 200,{'status':'ok'}
 if path=='auth/login' and m=='POST':
  a={'petugas@labloan.test':('Petugas',None),'nadia@example.com':('Mahasiswa','U01')}.get(b.get('email'))
  if not a or b.get('password')!='demo123':return 401,{'error':'Login gagal'}
  t=secrets.token_urlsafe(32);S[t]=a;return 200,dict(token=t,role=a[0],peminjam_id=a[1])
 if token not in S:return 401,{'error':'Silakan login'}
 role,uid=S[token]; admin=role=='Petugas'
 if path=='auth/logout' and m=='POST':S.pop(token);return 200,{'message':'Keluar'}
 e,*ids=path.split('/');i=ids[0] if ids else None
 if e=='laporan' and m=='GET' and admin:return 200,[row('peminjaman',k,v) for k,v in D['peminjaman'].items() if row('peminjaman',k,v)['status']=='Terlambat']
 if e not in D:return 404,{'error':'Endpoint tidak ditemukan'}
 if not admin and not (e=='alat' and m=='GET' or e=='peminjaman' and m in ['GET','POST']):return 403,{'error':'Akses ditolak'}
 d=D[e];old=d.get(i)
 if i and (not old or not admin and e=='peminjaman' and old['peminjam_id']!=uid):return 404,{'error':'Data tidak ditemukan'}
 if m=='GET':return 200,row(e,i,old) if i else [row(e,k,v) for k,v in d.items() if admin or e!='peminjaman' or v['peminjam_id']==uid]
 if m=='DELETE' and i:
  if e=='peminjaman' and not old['tgl_kembali']:raise ValueError('Transaksi aktif tidak boleh dihapus')
  if e!='peminjaman' and any(t['alat_id' if e=='alat' else 'peminjam_id']==i for t in D['peminjaman'].values()):raise ValueError('Data masih dirujuk transaksi')
  del d[i];return 200,{'message':'Dihapus'}
 if not (m=='POST' and not i or m=='PATCH' and i):return 405,{'error':'Metode tidak sesuai'}
 v={**(old or {}),**b}
 if e=='alat':
  fields=['nama','kategori','kondisi'];
  if v.get('kondisi') not in ['Baik','Rusak','Perawatan']:raise ValueError('Kondisi tidak valid')
 elif e=='peminjam':
  fields=['nim','nama','email'];
  if '@' not in v.get('email',''):raise ValueError('Email tidak valid')
  if any(k!=i and (x['nim']==v.get('nim') or x['email']==v.get('email')) for k,x in d.items()):raise ValueError('NIM atau email duplikat')
 else:
  fields=['alat_id','peminjam_id','tgl_pinjam','tgl_jatuh_tempo','tgl_kembali']
  if not old:
   if not admin:v['peminjam_id']=uid
   v.update(tgl_pinjam=today(),tgl_kembali=None)
   if v.get('alat_id') not in D['alat'] or status(v['alat_id'])!='Tersedia':raise ValueError('Alat tidak tersedia')
   if v.get('peminjam_id') not in D['peminjam']:raise ValueError('Peminjam tidak valid')
  else:
   for f in ['alat_id','peminjam_id','tgl_pinjam']:v[f]=old[f]
   if old['tgl_kembali'] and v.get('tgl_kembali')!=old['tgl_kembali']:raise ValueError('Pengembalian sudah tercatat')
  start=dt.date.fromisoformat(v['tgl_pinjam']);due=dt.date.fromisoformat(v['tgl_jatuh_tempo'])
  if due<start or v.get('tgl_kembali') and dt.date.fromisoformat(v['tgl_kembali'])<start:raise ValueError('Tanggal tidak valid')
 if any(not isinstance(v.get(f),str) or not v[f].strip() for f in fields if f!='tgl_kembali'):raise ValueError('Kolom wajib diisi')
 if not i:i={'alat':'A','peminjam':'U','peminjaman':'T'}[e]+str(max([int(k[1:]) for k in d] or [0])+1).zfill(3 if e=='peminjaman' else 2)
 d[i]={f:v[f] for f in fields};return (201 if m=='POST' else 200),row(e,i,d[i])
