// Browser-only demonstration; not a server or real authentication boundary.
const demoAPI = (function createDemo(){
 const D={alat:{A01:{nama:"Multimeter",kategori:"Elektronik",kondisi:"Baik"},A02:{nama:"Multimeter",kategori:"Elektronik",kondisi:"Baik"}},peminjam:{U01:{nim:"1301230001",nama:"Nadia",email:"nadia@example.com"}},peminjaman:{T001:{alat_id:"A01",peminjam_id:"U01",tgl_pinjam:"2026-11-17",tgl_jatuh_tempo:"2026-11-20",tgl_kembali:null}}};
 const sessions=new Map(),today=()=>new Date().toISOString().slice(0,10),fail=(msg)=>{throw new Error(msg)}, own=(obj,key)=>Object.hasOwn(obj,key);
 const validDate=v=>typeof v==="string"&&/^\d{4}-\d{2}-\d{2}$/.test(v)&&!Number.isNaN(Date.parse(v))&&new Date(v).toISOString().slice(0,10)===v;
 const status=id=>Object.values(D.peminjaman).some(t=>t.alat_id===id&&!t.tgl_kembali)?"Dipinjam":D.alat[id].kondisi==="Baik"?"Tersedia":"Tidak layak";
 function row(e,id){const v=D[e][id],r={id,...v};if(e==="alat")r.status=status(id);if(e==="peminjaman"){r.alat=D.alat[v.alat_id].nama;r.peminjam=D.peminjam[v.peminjam_id].nama;r.status=v.tgl_kembali?"Dikembalikan":v.tgl_jatuh_tempo<today()?"Terlambat":"Aktif"}return r}
 return async function demoAPI(path,method="GET",body={},token=""){
  const b=body||{};
  if(path==="health")return {status:"ok",mode:"browser-demo"};
  if(path==="auth/login"&&method==="POST"){
   const a=b.email==="petugas@labloan.test"?{role:"Petugas",peminjam_id:null}:b.email==="nadia@example.com"?{role:"Mahasiswa",peminjam_id:"U01"}:null;
   if(!a||b.password!=="demo123")fail("Login gagal");const t=globalThis.crypto?.randomUUID?.()||Math.random().toString(36);sessions.set(t,a);return {token:t,...a}
  }
  const u=sessions.get(token);if(!u)fail("Silakan login");const admin=u.role==="Petugas";
  if(path==="auth/logout"&&method==="POST"){sessions.delete(token);return {message:"Keluar"}}
  if(path==="laporan"&&method==="GET"){if(!admin)fail("Akses ditolak");return Object.keys(D.peminjaman).map(id=>row("peminjaman",id)).filter(r=>r.status==="Terlambat")}
  const [e,id,...rest]=path.split("/");if(rest.length||!own(D,e))fail("Endpoint tidak ditemukan");
  if(!admin&&!(e==="alat"&&method==="GET"||e==="peminjaman"&&["GET","POST"].includes(method)))fail("Akses ditolak");
  const d=D[e],old=id&&own(d,id)?d[id]:null;
  if(id&&(!old||!admin&&e==="peminjaman"&&old.peminjam_id!==u.peminjam_id))fail("Data tidak ditemukan");
  if(method==="GET")return id?row(e,id):Object.keys(d).filter(k=>admin||e!=="peminjaman"||d[k].peminjam_id===u.peminjam_id).map(k=>row(e,k));
  if(method==="DELETE"&&id){
   if(e==="peminjaman"&&!old.tgl_kembali)fail("Transaksi aktif tidak boleh dihapus");
   if(e!=="peminjaman"&&Object.values(D.peminjaman).some(t=>t[e==="alat"?"alat_id":"peminjam_id"]===id))fail("Data masih dirujuk transaksi");
   delete d[id];return {message:"Dihapus"}
  }
  if(!(method==="POST"&&!id||method==="PATCH"&&id))fail("Metode tidak sesuai");
  const v={...old,...b};let fields;
  if(e==="alat"){fields=["nama","kategori","kondisi"];if(!["Baik","Rusak","Perawatan"].includes(v.kondisi))fail("Kondisi tidak valid")}
  else if(e==="peminjam"){fields=["nim","nama","email"];if(typeof v.email!=="string"||!v.email.includes("@"))fail("Email tidak valid");if(Object.entries(d).some(([k,x])=>k!==id&&(x.nim===v.nim||x.email===v.email)))fail("NIM atau email duplikat")}
  else {
   fields=["alat_id","peminjam_id","tgl_pinjam","tgl_jatuh_tempo","tgl_kembali"];
   if(!old){if(!admin)v.peminjam_id=u.peminjam_id;v.tgl_pinjam=today();v.tgl_kembali=null;if(!own(D.alat,v.alat_id)||status(v.alat_id)!=="Tersedia")fail("Alat tidak tersedia");if(!own(D.peminjam,v.peminjam_id))fail("Peminjam tidak valid")}
   else {for(const f of ["alat_id","peminjam_id","tgl_pinjam"])v[f]=old[f];if(old.tgl_kembali&&old.tgl_kembali!==v.tgl_kembali)fail("Pengembalian sudah tercatat")}
   if(!validDate(v.tgl_jatuh_tempo)||v.tgl_jatuh_tempo<v.tgl_pinjam||(v.tgl_kembali!==null&&(!validDate(v.tgl_kembali)||v.tgl_kembali<v.tgl_pinjam)))fail("Tanggal tidak valid")
  }
  for(const f of fields)if(f!=="tgl_kembali"&&(typeof v[f]!=="string"||!v[f].trim()))fail("Kolom wajib diisi");
  const key=id||({alat:"A",peminjam:"U",peminjaman:"T"}[e]+String(Math.max(0,...Object.keys(d).map(k=>Number(k.slice(1))))+1).padStart(e==="peminjaman"?3:2,"0"));
  d[key]=Object.fromEntries(fields.map(f=>[f,v[f]]));return row(e,key)
 }
})();
