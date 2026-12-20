<<<PAGE 155>>>
1c This program weld.f is to solve the plane welding problem involving
2c solid-fluid mixture using finite element method
3c 12/21/89 by Albert Sheng rewritten from con_fem3.f
4c 4/15/90 by Albert Sheng
5     implicit double precision (a-h,o-z)
6     parameter(nmax=225,nemax=196,nbmax=60)
7     character*50 id,tpath,eppath,cctpath,coupath,pcase,matpath,nrun,
8    .          nvid,pnvid,cname,epcase
9     character*50 title
10    character*20 cid,nstatus,switch1,switch2
11    dimension fac(2*nmax,2*nmax),ipvt(2*nmax),wk(2*nmax)
12    common/path/id,tpath,eppath,cctpath,coupath,pcase,matpath,nrun,
13   .          nvid,pnvid,cname,epcase
14    common/geometry/nnode,nelem,time,dtime,beta,nbc,nbcq,nbct,ierr
15    common/temperature/theta(nmax),gtheta(nmax),ptheta(nmax),
16   .          dtheta(nmax),ptk3(nmax),tk3(nmax)
17    common/solid/su(2*nmax),du(2*nmax),psu(2*nmax)
18    common/fluid/fv(2*nmax),cfk(2*nmax),pfk(2*nmax)
19    common/matrix/sf1(2*nmax,2*nmax),sf3(2*nmax)
20    common/dump/begin,end
21    beta=0.6666666666
22    ierr=1.e-10
23    start=cputime(0.0)
24    open(7,file='case1')
25    read(7,10)title
26    read(7,*)begin,end,dtime,ptime
27    read(7,*)switch1,cputime
28    read(7,*)switch2,weldtime
29c read in the input file name
30    read(7,10)cname
31    open(14,file=cname)
32c read in the path indicators
33    read(7,10)id
34    read(7,10)tpath
35    read(7,10)eppath
36    read(7,10)cctpath
37    read(7,10)coupath
38    read(7,10)pcase
39    read(7,10)matpath
40 10 format(a50)
41c the initialization procedure
42    call clearup
43c read in the intermediate run indicator
44c   nrun : initial run
45c   nrun : intermediate run
46    read(7,10)nrun
47c if in intermediate run stage, get all the previous data
48    if(nrun.eq.'intermediate run')call get
49    if(nrun.eq.'initial run')then
50c read the data file
<<<PAGE 156>>>
51    call sfinput
52    call tinput
53    end if
54c open the standard output files
55    if(tpath.ne.'no theta')
56   .        open(8,file='theta.out')
57    if(cctpath.eq.'phase'.or.id.eq.'mixed')
58   .        open(9,file='fraction.out')
59    if((id.eq.'mixed'.or.id.eq.'all solid').and.tpath.ne.'theta only')
60   .        open(10,file='solid.out')
61    if((id.eq.'mixed'.or.id.eq.'all fluid').and.tpath.ne.'theta only')
62   .        open(11,file='fluid.out')
63    if(eppath.eq.'thermoviscoplastic')
64   .        open(12,file='inelastic.out')
65            open(13,file='error.out')
66    if(id.eq.'mixed')
67   .        open(14,file='grow.out')
68c c begin the time increment
69    do 100 time=begin,end,dtime
70    print*,'time',time
71    write(13,*)'the current time is ',time
72    niterate=1
73    if(nvid.eq.'mixed')then
74    ptime=dtime
75    else
76    ptime=1.
77    end if
78    if(tpath.ne.'no theta')then
79c calculating the temperature field
80    call temp
81c output the temperature distribution
82    if(abs(imod(nint(time/dtime),nint(ptime/dtime))).le.ierr)then
83    call toutput
84    end if
85    end if
86    if(tpath.eq.'theta only')go to 130
87c if all phase are fluid only, no need to determine solid
88    if(id.eq.'all fluid')go to 110
89c ****************for solid phase******************
90    call forms
91c solve the system equation for solid
92c subroutine for symetric matrix
93    call dl2lsf(2*nnode,sf1,2*nmax,sf3,su,fac,ipvt,wk)
94c solving the stress and other mechanical behaviors for solid
95    call sreform
96c if all phase are solid only, no need to determine fluid
97    if(id.eq.'all solid'.or.nvid.eq.'all solid')go to 120
98c form the system equation for fluid
99c ****************for fluid phase******************
100 110  call formf(niterate)
<<<PAGE 157>>>
101c solve the system equation for fluid
102    call dl2lrg(2*nnode,sf1,2*nmax,sf3,1,fv,fac,ipvt,wk)
103c solving the stress and other mechanical behaviors for fluid
104    call freform
105c output the fluid parameter without ptime
106    if(id.eq.'all fluid'.or.id.eq.'mixed')call foutput
107c output the solid parameter
108 120  if(abs(imod(nint(time/dtime),nint(ptime/dtime))).le.ierr)then
109    if(id.eq.'all solid'.or.id.eq.'mixed')call soutput
110    end if
111 130  stop=cputime(0.0)
112c check the cputime see if it exceeds 8 hours
113    print*,'the cputime so far is',(stop-start)/3600.,'hours'
114    if(switch1.eq.'on'.and.(stop-start)/3600.ge.cputime)call dump
115    if(switch2.eq.'on'.and.time.ge.weldtime)call dump
116 100  continue
117    stop=cputime(0.0)
118    write(13,*)'the cputime is ',(stop-start)/3600.,'hours'
119    stop
120    end
121
122
123
124    subroutine clearup
125    implicit double precision (a-h,o-z)
126    parameter(nmax=225,nemax=196,nbmax=60,nint=4*nemax)
127    character*50 id,tpath,eppath,cctpath,coupath,pcase,matpath,nrun,
128   .          nvid,pnvid,cname,epcase
129    common/path/id,tpath,eppath,cctpath,coupath,pcase,matpath,nrun,
130   .          nvid,pnvid,cname,epcase
131    common/fluid/fv(2*nmax),cfk(2*nmax),pfk(2*nmax)
132    common/s_stress/ssigmxx(nemax,4),ssigmyy(nemax,4),
133   .          ssigmxy(nemax,4),ssigmzz(nemax,4)
134    common/s_strain/dstrnxx(nemax,4),dstrnyy(nemax,4),
135   .          dstrnxy(nemax,4),dstrnzz(nemax,4),
136   .          dstrnexx(nemax,4),dstrneyy(nemax,4),
137   .          dstrnexy(nemax,4),dstrnezz(nemax,4),
138   .          dstrnpxx(nemax,4),dstrnpyy(nemax,4),
139   .          dstrnpxy(nemax,4),dstrnpzz(nemax,4),pwork(nemax,4)
140    common/tstrain/tstrnexx(nemax,4),tstrneyy(nemax,4),
141   .          tstrnexy(nemax,4),tstrnezz(nemax,4),
142   .          tstrnpxx(nemax,4),tstrnpyy(nemax,4),
143   .          tstrnpxy(nemax,4),tstrnpzz(nemax,4),
144   .          tstrnxx(nemax,4),tstrnyy(nemax,4),
145   .          tstrnxy(nemax,4),
146   .          p_zone(nemax,4)
147    common/back/omegaxx(nemax,4),omegayy(nemax,4),
148   .          omegaxy(nemax,4),omegazz(nemax,4)
149    common/f_stress/fsigmxx(nemax,4),fsigmyy(nemax,4),
150   .          fsigmxy(nemax,4),fsigmzz(nemax,4)
<<<PAGE 158>>>
151    common/f_strain/fstrnxx(nemax,4),fstrnyy(nemax,4),
152   .          fstrnxy(nemax,4),fstrnzz(nemax,4)
153    common/volume/sfrac(nmax),ffrac(nmax),sdensity(nmax),fdensity(nmax)
154    common/temperature/theta(nmax),gtheta(nmax),ptheta(nmax),
155   .          dtheta(nmax),ptk3(nmax),tk3(nmax)
156    common/phase/strnph(nmax),pstrnph(nmax),dstrnph(nmax),dvf(nmax),
157   .          va(nmax),vb(nmax),vf(nmax),vp(nmax),vm(nmax),tmax(nmax)
158    common/t/ne,inode,stemp,ftemp
159    data stemp,ftemp/5000.,5000./
160    data tmax/nmax*0./
161    data dvf/nmax*0./
162    data fv,cfk,pfk/nmax*0.,nmax*0.,nmax*0.,nmax*0.,nmax*0.,nmax*0./
163    data sdensity,fdensity/nmax*7.85e03,nmax*7.015e03/
164    data ssigmzz,dstrnzz,dstrnpzz,fsigmzz,fstrnzz/
165   .   nint*0.,nint*0.,nint*0. ,nint*0.,nint*0./
166    data tstrnexx,tstrneyy,tstrnexy,tstrnezz,
167   .  tstrnpxx,tstrnpyy,tstrnpxy,tstrnpzz/
168   .   nint*0.,nint*0.,nint*0.,nint*0.,
169   .   nint*0.,nint*0.,nint*0.,nint*0./
170    data omegaxx,omegayy,omegaxy,omegazz/
171   .   nint*0.,nint*0.,nint*0.,nint*0./
172    data gtheta,ptheta,theta/nmax*300.,nmax*300.,nmax*300./
173c check for inhomogeneous problem
174c    data theta,gtheta,ptheta/nmax*0.,nmax*0.,nmax*0./
175c check for analytical solution
176c    data theta,gtheta,ptheta/nmax*0.,nmax*0.,nmax*1./
177    if(id.eq.'all solid'.or.id.eq.'mixed')then
178    nvid='all solid'
179    pnvid='all solid'
180    do 10 i=1,nmax
181    sfrac(i)=1.
182    ffrac(i)=0.
183    va(i)=0.
184    vf(i)=0.
185    vp(i)=1.
186    vb(i)=0.
187    vm(i)=0.
188 10  continue
189    end if
190    if(id.eq.'all fluid')then
191    do 20 i=1,nmax
192    sfrac(i)=0.
193    ffrac(i)=1.
194 20  continue
195    end if
196    return
197    end
198
199
200
<<<PAGE 159>>>
201    subroutine get
202    implicit double precision (a-h,o-z)
203    parameter(nmax=225,nemax=196,nbmax=60)
204    character*40 sbc(2*nmax)
205    character*40 fbc(2*nmax)
206    character*50 id,tpath,eppath,cctpath,coupath,pcase,matpath,nrun,
207   .          nvid,pnvid,cname,epcase
208    character*4 bcq(nbmax)
209    common/path/id,tpath,eppath,cctpath,coupath,pcase,matpath,nrun,
210   .          nvid,pnvid,cname,epcase
211    common/geometry/nnode,nelem,time,dtime,beta,nbc,nbcq,nbct,ierr
212    common/shape/xcod(nmax),ycod(nmax),iel(nemax,4)
213    common/temperature/theta(nmax),gtheta(nmax),ptheta(nmax),
214   .          dtheta(nmax),ptk3(nmax),tk3(nmax)
215    common/t_boundary/bcq,itbd(nbmax,2),valueq(nbmax,2),ielt(nbmax),
216   .          valuet(nbmax)
217    common/s_boundary/sbc,svalue(2*nmax)
218    common/f_boundary/fbc,fvalue(2*nmax)
219    common/phase/strnph(nmax),pstrnph(nmax),dstrnph(nmax),dvf(nmax),
220   .          va(nmax),vb(nmax),vf(nmax),vp(nmax),vm(nmax),tmax(nmax)
221    common/solid/su(2*nmax),du(2*nmax),psu(2*nmax)
222    common/fluid/fv(2*nmax),cfk(2*nmax),pfk(2*nmax)
223    common/s_stress/ssigmxx(nemax,4),ssigmyy(nemax,4),
224   .          ssigmxy(nemax,4),ssigmzz(nemax,4)
225    common/s_strain/dstrnxx(nemax,4),dstrnyy(nemax,4),
226   .          dstrnxy(nemax,4),dstrnzz(nemax,4),
227   .          dstrnexx(nemax,4),dstrneyy(nemax,4),
228   .          dstrnexy(nemax,4),dstrnezz(nemax,4),
229   .          dstrnpxx(nemax,4),dstrnpyy(nemax,4),
230   .          dstrnpxy(nemax,4),dstrnpzz(nemax,4),pwork(nemax,4)
231    common/tstrain/tstrnexx(nemax,4),tstrneyy(nemax,4),
232   .          tstrnexy(nemax,4),tstrnezz(nemax,4),
233   .          tstrnpxx(nemax,4),tstrnpyy(nemax,4),
234   .          tstrnpxy(nemax,4),tstrnpzz(nemax,4),
235   .          tstrnxx(nemax,4),tstrnyy(nemax,4),
236   .          tstrnxy(nemax,4),
237   .          p_zone(nemax,4)
238    common/f_stress/fsigmxx(nemax,4),fsigmyy(nemax,4),
239   .          fsigmxy(nemax,4),fsigmzz(nemax,4)
240    common/f_strain/fstrnxx(nemax,4),fstrnyy(nemax,4),
241   .          fstrnxy(nemax,4),fstrnzz(nemax,4)
242    common/back/omegaxx(nemax,4),omegayy(nemax,4),
243   .          omegaxy(nemax,4),omegazz(nemax,4)
244    common/dump/begin,end
245    open(21,file='fem2.dump',form='unformatted')
246    read(21)id,tpath,eppath,cctpath,coupath,pcase,matpath,nrun,
247   .          nvid,pnvid,cname,epcase
248    read(21)nnode,nelem,time,dtime,nbc,nbcq,nbct
249c*********************************************
250    begin=time+dtime
<<<PAGE 160>>>
251c*********************************************
252    read(21)xcod,ycod,iel
253    read(21)theta,gtheta,ptheta,dtheta,ptk3
254    read(21)bcq,itbd,ielt,valuet
255    read(21)strnph,pstrnph,dstrnph,dvf,va,vb,vf,vp,vm,tmax
256    read(21)sbc,svalue,fbc,fvalue
257    read(21)du,psu
258    read(21)fv,cfk,pfk
259    read(21)ssigmxx,ssigmyy,ssigmxy,ssigmzz
260    read(21)dstrnxx,dstrnyy,dstrnxy,dstrnzz,
261   .      dstrnexx,dstrneyy,dstrnexy,dstrnezz,
262   .      dstrnpxx,dstrnpyy,dstrnpxy,dstrnpzz,pwork
263    read(21)tstrnexx,tstrneyy,tstrnexy,tstrnezz,
264   .      tstrnpxx,tstrnpyy,tstrnpxy,tstrnpzz,
265   .      tstrnxx,tstrnyy,tstrnxy
266    read(21)fsigmxx,fsigmyy,fsigmxy,fsigmzz
267    read(21)fstrnxx,fstrnyy,fstrnxy,fstrnzz
268    read(21)omegaxx,omegayy,omegaxy,omegazz
269    close (21)
270    return
271    end
272
273
274    subroutine sfinput
275    implicit double precision (a-h,o-z)
276    parameter(nmax=225,nemax=196,nbmax=60)
277    character*40 sbc(2*nmax)
278    character*40 fbc(2*nmax)
279    common/geometry/nnode,nelem,time,dtime,beta,nbc,nbcq,nbct,ierr
280    common/shape/xcod(nmax),ycod(nmax),iel(nemax,4)
281    common/s_boundary/sbc,svalue(2*nmax)
282    common/f_boundary/fbc,fvalue(2*nmax)
283c read the total number of the node
284    read(14,*)nnode
285c read the x and y coordinates for each node
286c depth already changed
287    do 10 i=1,nnode
288    read(14,*)k,x,y
289    xcod(k)=x
290    ycod(k)=y
291 10  continue
292c read the total number of element
293    read(14,*)nelem
294c read the order of the elemenet
295    do 20 i=1,nelem
296    read(14,*)k,iel(k,1),iel(k,2),iel(k,3),iel(k,4)
297 20  continue
298c read the total number of boundary node
299    read(14,*)nbc
300c read the boundary conditions for every prescribed nodes
<<<PAGE 161>>>
301c bc=0 solid displacement or fluid velocities prescribed
302c bc=1 solid forces fluid forces prescribed
303c initially the boundary condition only given by solid phase
304c value give boundary conditions
305    do 30 i=1,nbc
306    read(14,*)k,nsbcx,svalue(2*k-1),nsbcy,svalue(2*k ),
307   .          nfbcx,fvalue(2*k-1),nfbcy,fvalue(2*k )
308    if(nsbcx.eq.1)sbc(2*k-1)='x solid force prescribed'
309    if(nsbcx.eq.0)sbc(2*k-1)='x solid displ prescribed'
310    if(nsbcy.eq.1)sbc(2*k )='y solid force prescribed'
311    if(nsbcy.eq.0)sbc(2*k )='y solid displ prescribed'
312    if(nfbcx.eq.1)fbc(2*k-1)='x fluid force prescribed'
313    if(nfbcx.eq.0)fbc(2*k-1)='x fluid velocity prescribed'
314    if(nfbcy.eq.1)fbc(2*k )='y fluid force prescribed'
315    if(nfbcy.eq.0)fbc(2*k )='y fluid velocity prescribed'
316 30  continue
317    return
318    end
319
320
321    subroutine tinput
322    implicit double precision (a-h,o-z)
323    parameter(nmax=225,nemax=196,nbmax=60)
324    character*4 bcq(nbmax)
325    common/weld/qmax,rb,v,z0
326    common/geometry/nnode,nelem,time,dtime,beta,nbc,nbcq,nbct,ierr
327    common/t_boundary/bcq,itbd(nbmax,2),valueq(nbmax,2),ielt(nbmax),
328   .          valuet(nbmax)
329c read the coefficient of conductivity in m-kg unit
330    read(14,*)qmax,rb,v,z0
331c read the total number of boundary element for heat flux
332c including convection and radiation
333    read(14,*)nbcq
334c read the boundary conditions for every prescribed nodes
335c value give boundary conditions
336c note that leave the boundary condition of temperature prescribed
337c at the last
338c because the changing of the row and column is taken after all
339c matrics are calculated
340    do 30 i=1,nbcq
341    read(14,*)k,itbd(k,1),itbd(k,2),nbd,valueq(k,1),valueq(k,2)
342    if(nbd.eq.1)bcq(k)='heat'
343    if(nbd.eq.2)bcq(k)='radi'
344    if(nbd.eq.3)bcq(k)='weld'
345    if(nbd.eq.4)bcq(k)='butt'
346 30  continue
347c read the total number of the boundary conditions for temperature
348c prescribed
349    read(14,*)nbct
350c read the boundary condition where temperature is prescribed only
<<<PAGE 162>>>
351    do 40 i=1,nbct
352c bc=0 temperature prescribed
353    read(14,*)k,ielt(i),valuet(i)
354 40  continue
355    return
356    end
357
358
359    subroutine temp
360    implicit double precision (a-h,o-z)
361    parameter(nmax=225,nemax=196,nbmax=60)
362    dimension fac(2*nmax,2*nmax),ipvt(2*nmax),wk(2*nmax)
363    character*50 id,tpath,eppath,cctpath,coupath,pcase,matpath,nrun,
364   .          nvid,pnvid,cname,epcase
365    character*20 cid,nstatus
366    common/path/id,tpath,eppath,cctpath,coupath,pcase,matpath,nrun,
367   .          nvid,pnvid,cname,epcase
368    common/geometry/nnode,nelem,time,dtime,beta,nbc,nbcq,nbct,ierr
369    common/temperature/theta(nmax),gtheta(nmax),ptheta(nmax),
370   .          dtheta(nmax),ptk3(nmax),tk3(nmax)
371    common/matrix/sf1(2*nmax,2*nmax),sf3(2*nmax)
372    cid='check temperature'
373    niterate=1
374c determine the heat flux on the welding surface
375    call moveheat
376c format the matrix for solving the temperature
377 10  call formt
378c temperarily store theta to gtheta
379    do 5 i=1,nnode
380    gtheta(i)=theta(i)
381 5   continue
382c if tpath = 'theta only' no need to check subroutine
383    if(id.eq.'all fluid')then
384    call dl2lrg(nnode,sf1,2*nmax,sf3,1,theta,fac,ipvt,wk)
385    go to 20
386    end if
387c calculating the volume fractions
388    if(id.eq.'mixed')call volume
389    if(nvid.eq.'all fluid')go to 20
390c calculating volume fraction of phase transformation
391    if(cctpath.eq.'phase')call cctdiag
392 20  call dl2lrg(nnode,sf1,2*nmax,sf3,1,gtheta,fac,ipvt,wk)
393    call check(cid,nstatus,niterate)
394    if(nstatus.eq.'diverge')go to 10
395c if converge reform the temperature parameters
396    call treform
397    return
398    end
399
400
<<<PAGE 163>>>
401
402    subroutine moveheat
403    implicit double precision (a-h,o-z)
404    parameter(nmax=225,nemax=196,nbmax=60)
405    character*4 bcq(nbmax)
406    common/geometry/nnode,nelem,time,dtime,beta,nbc,nbcq,nbct,ierr
407    common/shape/xcod(nmax),ycod(nmax),iel(nemax,4)
408    common/t_boundary/bcq,itbd(nbmax,2),valueq(nbmax,2),ielt(nbmax),
409   .          valuet(nbmax)
410    common/weld/qmax,rb,v,z0
411    do 10 i=1,nbcq
412c on the welding surface, determine the heat flux
413    if(bcq(i).eq.'weld')then
414    valueq(i,1)=qlaser(xcod(itbd(i,1)),ycod(itbd(i,1)),time)
415    valueq(i,2)=qlaser(xcod(itbd(i,2)),ycod(itbd(i,2)),time)
416    end if
417 10  continue
418    return
419    end
420
421
422    function qlaser(x,y,time)
423    implicit double precision (a-h,o-z)
424    common/weld/qmax,rb,v,z0
425c assume the center of the heat source is moving on (x0,y0,z0)
426    x0=0.
427    y0=0.
428    weldtime=time
429    z=z0-v*weldtime
430    rr=(x-x0)*(x-x0)+(y-y0)*(y-y0)+(z*z)
431    qlaser=qmax/(2.*3.14159*rb*rb)*exp(-rr/(2.*rb*rb))
432    return
433    end
434
435
436
437    subroutine formt
438    implicit double precision (a-h,o-z)
439    parameter(nmax=225,nemax=196,nbmax=60)
440    dimension sf2(nmax,nmax)
441    character*50 id,tpath,eppath,cctpath,coupath,pcase,matpath,nrun,
442   .          nvid,pnvid,cname,epcase
443    character*4 bcq(nbmax)
444    common/path/id,tpath,eppath,cctpath,coupath,pcase,matpath,nrun,
445   .          nvid,pnvid,cname,epcase
446    common/weld/qmax,rb,v,z0
447    common/geometry/nnode,nelem,time,dtime,beta,nbc,nbcq,nbct,ierr
448    common/shape/xcod(nmax),ycod(nmax),iel(nemax,4)
449    common/temperature/theta(nmax),gtheta(nmax),ptheta(nmax),
450   .          dtheta(nmax),ptk3(nmax),tk3(nmax)
<<<PAGE 164>>>
451    common/t_boundary/bcq,itbd(nbmax,2),valueq(nbmax,2),ielt(nbmax),
452   .          valuet(nbmax)
453    common/solid/su(2*nmax),du(2*nmax),psu(2*nmax)
454    common/fluid/fv(2*nmax),cfk(2*nmax),pfk(2*nmax)
455    common/matrix/sf1(2*nmax,2*nmax),sf3(2*nmax)
456    common/volume/sfrac(nmax),ffrac(nmax),sdensity(nmax),fdensity(nmax)
457    common/phase/strnph(nmax),pstrnph(nmax),dstrnph(nmax),dvf(nmax),
458   .          va(nmax),vb(nmax),vf(nmax),vp(nmax),vm(nmax),tmax(nmax)
459    common/s_stress/ssigmxx(nemax,4),ssigmyy(nemax,4),
460   .          ssigmxy(nemax,4),ssigmzz(nemax,4)
461    common/s_strain/dstrnxx(nemax,4),dstrnyy(nemax,4),
462   .          dstrnxy(nemax,4),dstrnzz(nemax,4),
463   .          dstrnexx(nemax,4),dstrneyy(nemax,4),
464   .          dstrnexy(nemax,4),dstrnezz(nemax,4),
465   .          dstrnpxx(nemax,4),dstrnpyy(nemax,4),
466   .          dstrnpxy(nemax,4),dstrnpzz(nemax,4),pwork(nemax,4)
467    common/f_stress/fsigmxx(nemax,4),fsigmyy(nemax,4),
468   .          fsigmxy(nemax,4),fsigmzz(nemax,4)
469    common/f_strain/fstrnxx(nemax,4),fstrnyy(nemax,4),
470   .          fstrnxy(nemax,4),fstrnzz(nemax,4)
471    common/t_link/vpwork(4),flwork(4),sdists(4),svx(4),svy(4),
472   .          fvx(4),fvy(4),sk1(4,4),sk2(4,4),source(4),sk3(4,4)
473    common/rada/rad(2,2),rad0(2)
474    common/hot/heat(2)
475c initialize the matrics
476    do 10 j=1,nnode
477    do 20 i=1,nnode
478    sf1(i,j)=0.
479    sf2(i,j)=0.
480 20  continue
481    sf3(j)=0.
482    tk3(j)=0.
483 10  continue
484    do 50 ne=1,nelem
485    ip1=iel(ne,1)
486    ip2=iel(ne,2)
487    ip3=iel(ne,3)
488    ip4=iel(ne,4)
489c determine the solid velocity
490    svx(1)=du(2*ip1-1)/dtime
491    svy(1)=du(2*ip1  )/dtime
492    svx(2)=du(2*ip2-1)/dtime
493    svy(2)=du(2*ip2  )/dtime
494    svx(3)=du(2*ip3-1)/dtime
495    svy(3)=du(2*ip3  )/dtime
496    svx(4)=du(2*ip4-1)/dtime
497    svy(4)=du(2*ip4  )/dtime
498c determine the total velocity
499    fvx(1)=fv(2*ip1-1)
500    fvy(1)=fv(2*ip1  )
<<<PAGE 165>>>
501    fvx(2)=fv(2*ip2-1)
502    fvy(2)=fv(2*ip2  )
503    fvx(3)=fv(2*ip3-1)
504    fvy(3)=fv(2*ip3  )
505    fvx(4)=fv(2*ip4-1)
506    fvy(4)=fv(2*ip4  )
507    if (coupath.eq.'no coupling')go to 55
508c determine the coupling terms
509c plastic work terms for solid in the integrating points
510    vpwork(1)=(ssigmxx(ne,1)*dstrnpxx(ne,1)/dtime+
511   .          ssigmyy(ne,1)*dstrnpyy(ne,1)/dtime+
512   .       2.*ssigmxy(ne,1)*dstrnpxy(ne,1)/dtime+
513   .          ssigmzz(ne,1)*dstrnpzz(ne,1)/dtime)*1.e06
514    vpwork(2)=(ssigmxx(ne,2)*dstrnpxx(ne,2)/dtime+
515   .          ssigmyy(ne,2)*dstrnpyy(ne,2)/dtime+
516   .       2.*ssigmxy(ne,2)*dstrnpxy(ne,2)/dtime+
517   .          ssigmzz(ne,2)*dstrnpzz(ne,2)/dtime)*1.e06
518    vpwork(3)=(ssigmxx(ne,3)*dstrnpxx(ne,3)/dtime+
519   .          ssigmyy(ne,3)*dstrnpyy(ne,3)/dtime+
520   .       2.*ssigmxy(ne,3)*dstrnpxy(ne,3)/dtime+
521   .          ssigmzz(ne,3)*dstrnpzz(ne,3)/dtime)*1.e06
522    vpwork(4)=(ssigmxx(ne,4)*dstrnpxx(ne,4)/dtime+
523   .          ssigmyy(ne,4)*dstrnpyy(ne,4)/dtime+
524   .       2.*ssigmxy(ne,4)*dstrnpxy(ne,4)/dtime+
525   .          ssigmzz(ne,4)*dstrnpzz(ne,4)/dtime)*1.e06
526c dialation strain rate for solid in the integrating points
527c change to dilation stress rate
528    sdists(1)=(dstrnexx(ne,1)+dstrneyy(ne,1)+dstrnezz(ne,1))/dtime*1.e06
529    sdists(2)=(dstrnexx(ne,2)+dstrneyy(ne,2)+dstrnezz(ne,2))/dtime*1.e06
530    sdists(3)=(dstrnexx(ne,3)+dstrneyy(ne,3)+dstrnezz(ne,3))/dtime*1.e06
531    sdists(4)=(dstrnexx(ne,4)+dstrneyy(ne,4)+dstrnezz(ne,4))/dtime*1.e06
532c work done by fluid in the integrating points
533    flwork(1)=fsigmxx(ne,1)*fstrnxx(ne,1)+
534   .          fsigmyy(ne,1)*fstrnyy(ne,1)+
535   .       2.*fsigmxy(ne,1)*fstrnxy(ne,1)
536    flwork(2)=fsigmxx(ne,2)*fstrnxx(ne,2)+
537   .          fsigmyy(ne,2)*fstrnyy(ne,2)+
538   .       2.*fsigmxy(ne,2)*fstrnxy(ne,2)
539    flwork(3)=fsigmxx(ne,3)*fstrnxx(ne,3)+
540   .          fsigmyy(ne,3)*fstrnyy(ne,3)+
541   .       2.*fsigmxy(ne,3)*fstrnxy(ne,3)
542    flwork(4)=fsigmxx(ne,4)*fstrnxx(ne,4)+
543   .          fsigmyy(ne,4)*fstrnyy(ne,4)+
544   .       2.*fsigmxy(ne,4)*fstrnxy(ne,4)
545 55  call tshape(xcod(ip1),ycod(ip1),xcod(ip2),ycod(ip2),
546   .       xcod(ip3),ycod(ip3),xcod(ip4),ycod(ip4),
547   .       sdensity(ip1),fdensity(ip1),sdensity(ip2),
548   .       fdensity(ip2),sdensity(ip3),fdensity(ip3),
549   .       sdensity(ip4),fdensity(ip4),
550   .       theta(ip1),theta(ip2),theta(ip3),theta(ip4),
<<<PAGE 166>>>
551   .       sfrac(ip1),sfrac(ip2),sfrac(ip3),sfrac(ip4),
552   .       ffrac(ip1),ffrac(ip2),ffrac(ip3),ffrac(ip4),
553   .       dvf(ip1)/dtime,dvf(ip2)/dtime,dvf(ip3)/dtime,dvf(ip4)/dtime)
554    do 70 i=1,4
555    tk3(iel(ne,i))=tk3(iel(ne,i))+source(i)
556    do 80 j=1,4
557    sf1(iel(ne,i),iel(ne,j))=sf1(iel(ne,i),iel(ne,j))+sk1(i,j)
558    sf2(iel(ne,i),iel(ne,j))=sf2(iel(ne,i),iel(ne,j))+sk2(i,j)+sk3(i,j)
559 80  continue
560 70  continue
561 50  continue
562c calculate and add the boundary condition
563    do 100 i=1,nbcq
564    heat(1)=0.
565    heat(1)=0.
566    rad(1,1)=0.
567    rad(1,2)=0.
568    rad(2,1)=0.
569    rad(2,2)=0.
570    rad0(1)=0.
571    rad0(2)=0.
572c calculate the heat input boundary conditions
573    if(bcq(i).eq.'heat'.or.bcq(i).eq.'weld')then
574    call heatbd(xcod(itbd(i,1)),ycod(itbd(i,1)),
575   .          xcod(itbd(i,2)),ycod(itbd(i,2)),
576   .          valueq(i,1),valueq(i,2))
577    tk3(itbd(i,1))=tk3(itbd(i,1))+heat(1)
578    tk3(itbd(i,2))=tk3(itbd(i,2))+heat(2)
579    end if
580c setting the heat conduction for hc* on the buttom
581    if(bcq(i).eq.'butt')then
582    call radb(xcod(itbd(i,1)),ycod(itbd(i,1)),
583   .       xcod(itbd(i,2)),ycod(itbd(i,2)),
584   .       theta(itbd(i,1)),theta(itbd(i,2)),
585   .       sfrac(itbd(i,1)),sfrac(itbd(i,2)),
586   .       ffrac(itbd(i,1)),ffrac(itbd(i,2)))
587    else
588c heat conduction for air. Any boundary except butt will subject
589c air cooling
590c set up a switch for air cooling only after heat source passed
591    if(abs(xcod(itbd(i,1))).gt.1.e-10.and.
592   . abs(xcod(itbd(i,2))).gt.1.e-10)then
593    call radi(xcod(itbd(i,1)),ycod(itbd(i,1)),
594   .       xcod(itbd(i,2)),ycod(itbd(i,2)),
595   .       theta(itbd(i,1)),theta(itbd(i,2)),
596   .       sfrac(itbd(i,1)),sfrac(itbd(i,2)),
597   .       ffrac(itbd(i,1)),ffrac(itbd(i,2)))
598    end if
599    end if
600    sf2(itbd(i,1),itbd(i,1))=sf2(itbd(i,1),itbd(i,1))+rad(1,1)
<<<PAGE 167>>>
601    sf2(itbd(i,1),itbd(i,2))=sf2(itbd(i,1),itbd(i,2))+rad(1,2)
602    sf2(itbd(i,2),itbd(i,1))=sf2(itbd(i,2),itbd(i,1))+rad(2,1)
603    sf2(itbd(i,2),itbd(i,2))=sf2(itbd(i,2),itbd(i,2))+rad(2,2)
604    tk3(itbd(i,1))=tk3(itbd(i,1))+rad0(1)
605    tk3(itbd(i,2))=tk3(itbd(i,2))+rad0(2)
606 100  continue
607    do 130 i=1,nnode
608    do 131 j=1,nnode
609    sf3(i)=sf3(i)+(sf1(i,j)-(1.-beta)*dtime*sf2(i,j))*ptheta(j)
610    sf1(i,j)=sf1(i,j)+beta*dtime*sf2(i,j)
611 131  continue
612    sf3(i)=sf3(i)+
613   .(beta*tk3(i)+(1.-beta)*ptk3(i))*dtime
614 130  continue
615c change the global matrix by putting the temperature boundary conditions
616    do 110 i=1,nbct
617    do 120 j=1,nnode
618    if(ielt(i).eq.j)then
619c using general fem stradge
620    sf1(j,j)=1.
621    sf3(ielt(i))=valuet(i)
622    else
623    sf3(j)=sf3(j)-sf1(j,ielt(i))*valuet(i)
624    sf1(j,ielt(i))=0.
625    sf1(ielt(i),j)=0.
626    end if
627 120  continue
628 110  continue
629    return
630    end
631
632
633    subroutine tshape(x1,y1,x2,y2,x3,y3,x4,y4,
634   .          sd1,fd1,sd2,fd2,sd3,fd3,sd4,fd4,
635   .          th1,th2,th3,th4,
636   .          sf1,sf2,sf3,sf4,ff1,ff2,ff3,ff4,
637   .          dvf1,dvf2,dvf3,dvf4)
638    implicit double precision (a-h,o-z)
639    common/t_link/vpwork(4),flwork(4),sdists(4),svx(4),svy(4),
640   .          fvx(4),fvy(4),sk1(4,4),sk2(4,4),source(4),sk3(4,4)
641    common/tconst/scond,fcond,scv,fcv,convection
642    dimension x(4),y(4),xi(2),eta(2),vjn(2,2),derin(2,4),shapn(4),
643   .       b(2,4),tmat1(4,2)
644    common/sconst/emode(3,3),rmu,rlambda,e,poisson,bulk,expcof
645    character*15 pcase
646    data xi   / -0.57735026,0.57735026/
647    data eta  / -0.57735026,0.57735026/
648    x(1)=x1
649    y(1)=y1
650    x(2)=x2
<<<PAGE 168>>>
651    y(2)=y2
652    x(3)=x3
653    y(3)=y3
654    x(4)=x4
655    y(4)=y4
656c initialize
657    do 10 j=1,4
658    do 20 i=1,4
659    sk1(i,j)=0.
660    sk2(i,j)=0.
661    sk3(i,j)=0.
662 20  continue
663    svx(j)=0.
664    svy(j)=0.
665    source(j)=0.
666 10  continue
667    do 30 ixi=1,2
668    do 40 ieta=1,2
669c define the order of the internal point
670    if(ixi.eq.1.and.ieta.eq.1)kk=1
671    if(ixi.eq.2.and.ieta.eq.1)kk=2
672    if(ixi.eq.2.and.ieta.eq.2)kk=3
673    if(ixi.eq.1.and.ieta.eq.2)kk=4
674c define the shape function in an usual way
675    shapn(1)=(1.-xi(ixi))*(1.-eta(ieta))/4.
676    shapn(2)=(1.+xi(ixi))*(1.-eta(ieta))/4.
677    shapn(3)=(1.+xi(ixi))*(1.+eta(ieta))/4.
678    shapn(4)=(1.-xi(ixi))*(1.+eta(ieta))/4.
679c interpolating the coordinate
680    xx=shapn(1)*x(1)+shapn(2)*x(2)+shapn(3)*x(3)+shapn(4)*x(4)
681    yy=shapn(1)*y(1)+shapn(2)*y(2)+shapn(3)*y(3)+shapn(4)*y(4)
682c interpolating the volume fraciton of the solid phase
683    svolume=sf1*shapn(1)+sf2*shapn(2)+
684   .       sf3*shapn(3)+sf4*shapn(4)
685c interpolating the volume fraciton of the liquid phase
686    fvolume=ff1*shapn(1)+ff2*shapn(2)+
687   .       ff3*shapn(3)+ff4*shapn(4)
688c interpolating the solid density
689    sdensity=sd1*shapn(1)+sd2*shapn(2)+
690   .       sd3*shapn(3)+sd4*shapn(4)
691c interpolating the liquid density
692    fdensity=fd1*shapn(1)+fd2*shapn(2)+
693   .       fd3*shapn(3)+fd4*shapn(4)
694c interpolating the total density
695    density=
696   . (sf1*sd1+ff1*fd1)*shapn(1)+(sf2*sd2+ff2*fd2)*shapn(2)+
697   . (sf3*sd3+ff3*fd3)*shapn(3)+(sf4*sd4+ff4*fd4)*shapn(4)
698c interpolating the temperature according to the nodal temperature
699    thetaint=th1*shapn(1)+th2*shapn(2)+
700   .       th3*shapn(3)+th4*shapn(4)
<<<PAGE 169>>>
701    call thermo(thetaint)
702    expcof=1.17e-05
703    call smodulus(thetaint,0.,0.)
704c determine the conductivity
705    conduct=svolume*scond+fvolume*fcond
706c determine the rho c
707    rouc=
708   . (sf1*sd1*scv+ff1*fd1*fcv)*shapn(1)+
709   . (sf2*sd2*scv+ff2*fd2*fcv)*shapn(2)+
710   . (sf3*sd3*scv+ff3*fd3*fcv)*shapn(3)+
711   . (sf4*sd4*scv+ff4*fd4*fcv)*shapn(4)
712c interpolating the fluid velocity - solid velocity
713    dsfvx=(fvx(1)-svx(1)*sf1)*shapn(1)+(fvx(2)-svx(2)*sf2)*shapn(2)+
714   .     (fvx(3)-svx(3)*sf3)*shapn(3)+(fvx(4)-svx(4)*sf4)*shapn(4)
715    dsfvy=(fvy(1)-svy(1)*sf1)*shapn(1)+(fvy(2)-svy(2)*sf2)*shapn(2)+
716   .     (fvy(3)-svy(3)*sf3)*shapn(3)+(fvy(4)-svy(4)*sf4)*shapn(4)
717c the derivatives using usual shape functions
718    derin(1,1)=-(1.-eta(ieta))/4.
719    derin(1,2)= (1.-eta(ieta))/4.
720    derin(1,3)= (1.+eta(ieta))/4.
721    derin(1,4)=-(1.+eta(ieta))/4.
722
723    derin(2,1)=-(1.-xi(ixi))/4.
724    derin(2,2)=-(1.+xi(ixi))/4.
725    derin(2,3)= (1.+xi(ixi))/4.
726    derin(2,4)= (1.-xi(ixi))/4.
727c initilize the jacobian matrix
728    do 50 i=1,2
729    do 60 j=1,2
730    vjn(i,j)=0.
731 60  continue
732 50  continue
733c define jacobian components
734    do 100 nn=1,4
735c jacobian of usual shape functions
736    vjn(1,1)=vjn(1,1)+derin(1,nn)*x(nn)
737    vjn(1,2)=vjn(1,2)+derin(1,nn)*y(nn)
738    vjn(2,1)=vjn(2,1)+derin(2,nn)*x(nn)
739    vjn(2,2)=vjn(2,2)+derin(2,nn)*y(nn)
740 100  continue
741c calculate the jacobian
742    vjacon=vjn(1,1)*vjn(2,2)-vjn(1,2)*vjn(2,1)
743    dn1x= (derin(1,1)*vjn(2,2)-derin(2,1)*vjn(1,2))/vjacon
744    dn2x= (derin(1,2)*vjn(2,2)-derin(2,2)*vjn(1,2))/vjacon
745    dn3x= (derin(1,3)*vjn(2,2)-derin(2,3)*vjn(1,2))/vjacon
746    dn4x= (derin(1,4)*vjn(2,2)-derin(2,4)*vjn(1,2))/vjacon
747    dn1y=(-derin(1,1)*vjn(2,1)+derin(2,1)*vjn(1,1))/vjacon
748    dn2y=(-derin(1,2)*vjn(2,1)+derin(2,2)*vjn(1,1))/vjacon
749    dn3y=(-derin(1,3)*vjn(2,1)+derin(2,3)*vjn(1,1))/vjacon
750    dn4y=(-derin(1,4)*vjn(2,1)+derin(2,4)*vjn(1,1))/vjacon
<<<PAGE 170>>>
751    b(1,1)=dn1x
752    b(1,2)=dn2x
753    b(1,3)=dn3x
754    b(1,4)=dn4x
755
756    b(2,1)=dn1y
757    b(2,2)=dn2y
758    b(2,3)=dn3y
759    b(2,4)=dn4y
760c determine the matrix assicoated with convection term
761    tmat1(1,1)=shapn(1)*dsfvx*fdensity*fcv*fvolume
762    tmat1(1,2)=shapn(1)*dsfvy*fdensity*fcv*fvolume
763    tmat1(2,1)=shapn(2)*dsfvx*fdensity*fcv*fvolume
764    tmat1(2,2)=shapn(2)*dsfvy*fdensity*fcv*fvolume
765    tmat1(3,1)=shapn(3)*dsfvx*fdensity*fcv*fvolume
766    tmat1(3,2)=shapn(3)*dsfvy*fdensity*fcv*fvolume
767    tmat1(4,1)=shapn(4)*dsfvx*fdensity*fcv*fvolume
768    tmat1(4,2)=shapn(4)*dsfvy*fdensity*fcv*fvolume
769c determine the total work terms
770    qlatent=(shapn(1)*dvf1+shapn(2)*dvf2+shapn(3)*dvf3+shapn(4)*dvf4)*
771   .       6.6108e09*vjacon
772    work=(svolume*(vpwork(kk)-3.*bulk*sdists(kk)*expcof*thetaint)+
773   .    fvolume*flwork(kk))*vjacon
774    twork=work+qlatent
775    source(1)=source(1)+shapn(1)*twork
776    source(2)=source(2)+shapn(2)*twork
777    source(3)=source(3)+shapn(3)*twork
778    source(4)=source(4)+shapn(4)*twork
779    do 200 i=1,4
780    do 210 j=1,4
781c calculate the matrix associated with time derivative term
782    sk1(i,j)=sk1(i,j)+rouc*shapn(i)*shapn(j)*vjacon
783    do 220 k=1,2
784    sk2(i,j)=sk2(i,j)+conduct*b(k,i)*b(k,j)*vjacon
785    sk3(i,j)=sk3(i,j)+   tmat1(i,k)*b(k,j)*vjacon
786 220  continue
787 210  continue
788 200  continue
789 40  continue
790 30  continue
791    return
792    end
793
794
795    subroutine heatbd(x1,y1,x2,y2,value1,value2)
796    implicit double precision (a-h,o-z)
797    dimension xi(2)
798    common/hot/heat(2)
799    data xi   / -0.57735026,0.57735026/
800c initialize the matrics
<<<PAGE 171>>>
801    heat(1)=0.
802    heat(2)=0.
803c calculate the jacobian (half of the total length)
804    vjacob=sqrt((x1-x2)**2+(y1-y2)**2)/2.
805    do 30 ixi=1,2
806    w1=(1.-xi(ixi))/2.
807    w2=(1.+xi(ixi))/2.
808    qvalue=value1*(1.-xi(ixi))/2.+value2*(1.+xi(ixi))/2.
809    heat(1)=heat(1)+qvalue*w1*vjacob
810    heat(2)=heat(2)+qvalue*w2*vjacob
811 30  continue
812    return
813    end
814
815
816    subroutine radb(x1,y1,x2,y2,t1,t2,s1,s2,f1,f2)
817    implicit double precision (a-h,o-z)
818    dimension xi(2)
819    common/rada/rad(2,2),rad0(2)
820    data xi   / -0.57735026,0.57735026/
821    rad0(1)=0.
822    rad0(2)=0.
823    rad(1,1)=0.
824    rad(1,2)=0.
825    rad(2,1)=0.
826    rad(2,2)=0.
827c calculate the jacobian (half of the total length)
828    vjacob=sqrt((x1-x2)**2+(y1-y2)**2)/2.
829    do 30 ixi=1,2
830    shp1=(1.-xi(ixi))/2.
831    shp2=(1.+xi(ixi))/2.
832c interpolate the temperature and volume fraction
833    theta=t1*shp1+t2*shp2
834    svolume=s1*shp1+s2*shp2
835    fvolume=f1*shp1+f2*shp2
836c radiation for the surface area
837c    call thermo(theta)
838c### change buttom to be air cooling
839c    coefrad=2904.63
840    coefrad=48.41
841    rad(1,1)=rad(1,1)+coefrad*shp1*shp1*vjacob
842    rad(1,2)=rad(1,2)+coefrad*shp1*shp2*vjacob
843    rad(2,1)=rad(2,1)+coefrad*shp2*shp1*vjacob
844    rad(2,2)=rad(2,2)+coefrad*shp2*shp2*vjacob
845c radiation for the ambiant temperature
846    rad0(1)=rad0(1)+coefrad*shp1*300.*vjacob
847    rad0(2)=rad0(2)+coefrad*shp2*300.*vjacob
848 30  continue
849    return
850    end
<<<PAGE 172>>>
851
852    subroutine radi(x1,y1,x2,y2,t1,t2,s1,s2,f1,f2)
853    implicit double precision (a-h,o-z)
854    dimension xi(2)
855    common/rada/rad(2,2),rad0(2)
856    common/tconst/scond,fcond,scv,fcv,convection
857    data xi   / -0.57735026,0.57735026/
858    rad0(1)=0.
859    rad0(2)=0.
860    rad(1,1)=0.
861    rad(1,2)=0.
862    rad(2,1)=0.
863    rad(2,2)=0.
864c calculate the jacobian (half of the total length)
865    vjacob=sqrt((x1-x2)**2+(y1-y2)**2)/2.
866    do 30 ixi=1,2
867    shp1=(1.-xi(ixi))/2.
868    shp2=(1.+xi(ixi))/2.
869c interpolate the temperature and volume fraction
870    theta=t1*shp1+t2*shp2
871    svolume=s1*shp1+s2*shp2
872    fvolume=f1*shp1+f2*shp2
873c radiation for the surface area
874    call thermo(theta)
875c emissivity pi=0.79 from Li
876    pi=0.79
877c radiation for the surface area
878    rad(1,1)=rad(1,1)+convection*shp1*shp1*vjacob+
879   . (pi*5.67e-8*(theta+300.)*(theta**2+300.**2))*shp1*shp1*vjacob
880    rad(1,2)=rad(1,2)+convection*shp1*shp2*vjacob+
881   . (pi*5.67e-8*(theta+300.)*(theta**2+300.**2))*shp1*shp2*vjacob
882    rad(2,1)=rad(2,1)+convection*shp2*shp1*vjacob+
883   . (pi*5.67e-8*(theta+300.)*(theta**2+300.**2))*shp2*shp1*vjacob
884    rad(2,2)=rad(2,2)+convection*shp2*shp2*vjacob+
885   . (pi*5.67e-8*(theta+300.)*(theta**2+300.**2))*shp2*shp2*vjacob
886c emissivity pi=0.79 from Li
887    pi=0.79
888c Stefan-Boltzmann constant 5.67 e-8 W/m2 K4
889    rad0(1)=rad0(1)+convection*shp1*300.*vjacob+300.*
890   . (pi*5.67e-8*(theta+300.)*(theta**2+300.**2))*shp1*vjacob
891    rad0(2)=rad0(2)+convection*shp2*300.*vjacob+300.*
892   . (pi*5.67e-8*(theta+300.)*(theta**2+300.**2))*shp2*vjacob
893 30  continue
894    return
895    end
896
897
898
899
900    subroutine volume
<<<PAGE 173>>>
901    implicit double precision (a-h,o-z)
902    parameter(nmax=225,nemax=196,nbmax=60)
903    character*50 id,tpath,eppath,cctpath,coupath,pcase,matpath,nrun,
904   .          nvid,pnvid,cname,epcase
905    common/path/id,tpath,eppath,cctpath,coupath,pcase,matpath,nrun,
906   .          nvid,pnvid,cname,epcase
907    common/temperature/theta(nmax),gtheta(nmax),ptheta(nmax),
908   .          dtheta(nmax),ptk3(nmax),tk3(nmax)
909    common/volume/sfrac(nmax),ffrac(nmax),sdensity(nmax),fdensity(nmax)
910    common/growth/psfrac(nmax),growth(nemax,2)
911    common/geometry/nnode,nelem,time,dtime,beta,nbc,nbcq,nbct,ierr
912    common/t/ne,inode,stemp,ftemp
913c set up the carbon content
914    data x/.19/
915c    data x/.3/
916c set up the upper and lower limit of the phase diagram
917    data theta1,theta2,dtheta0,a,b/1535.,1130.,-405.,1.7,4.3/
918c determine the upper limit of the transition temperature
919    ftemp=theta1+x/b*dtheta0
920c determine the lower limit of the transition temperature
921    stemp=theta1+x/a*dtheta0
922c initialize the volume fraction indicator
923    nsum=0
924c replace the previous status
925    pnvid=nvid
926    nvid='all solid'
927    do 10 i=1,nnode
928c store the previous fraction to psfrac
929    psfrac(i)=sfrac(i)
930c calculating the density of the solid phase kg/m3
931    sdensity(i)=7.85e03
932c is set to be room temperature
933    thetax=theta(i)-273.
934c calculating the density of the fluid phase kg/m3
935    if(theta(i)-273..ge.1130.)then
936    if(thetax.gt.5000.)then
937    fdensity(i)=3.955e3
938    else
939    fdensity(i)=(7.015-(thetax-1535.)*0.883e-03)*1000.
940    end if
941    else
942    fdensity(i)=sdensity(i)
943    end if
944c if the temperature larger than 1535. all become fluid
945    if(thetax.gt.1535.)then
946    ffrac(i)=1.
947    sfrac(i)=0.
948    end if
949c if the temperature smaller than 1130. all become solid
950    if(thetax.lt.1130.)then
<<<PAGE 174>>>
951    ffrac(i)=0.
952    sfrac(i)=1.
953    end if
954c if in between calculating by phase diagram
955    if(thetax.ge.1130..and.thetax.le.1535.)then
956c calculating the weight fraction of c in solid
957    sx=(thetax-theta1)/dtheta0*a
958c calculating the weight fraction of c in liquid
959    fx=(thetax-theta1)/dtheta0*b
960c if the x is inside the rage
961    if(x.ge.sx.and.x.le.fx)then
962c calculating the volume fraction of the liquid phase
963    ffrac(i)=sdensity(i)*(sx-x)/
964   .(fdensity(i)*(x-fx)+sdensity(i)*(sx-x))
965c calculating the volume fraction of the solid phase
966    sfrac(i)=1.-ffrac(i)
967    end if
968c check if the calculated value is out of the range
969    if(x.gt.fx)then
970    ffrac(i)=1.
971    sfrac(i)=0.
972    end if
973    if(x.lt.sx)then
974    ffrac(i)=0.
975    sfrac(i)=1.
976    end if
977    end if
978c accumulate the volume fraction indicator
979    if(sfrac(i).eq.1.)nsum=nsum+1
980 10  continue
981    if(nsum.eq.nnode)nvid='all solid'
982    if(nsum.eq.0)nvid='all fluid'
983    if(nsum.gt.0.and.nsum.lt.nnode)nvid='mixed'
984    print*,nvid
985    return
986    end
987
988
989c calculating phase transformation from temperature
990    subroutine cctdiag
991    implicit double precision (a-h,o-z)
992    parameter(nmax=225,nemax=196,nbmax=60)
993    character*20 area
994    common/geometry/nnode,nelem,time,dtime,beta,nbc,nbcq,nbct,ierr
995    common/volume/sfrac(nmax),ffrac(nmax),sdensity(nmax),fdensity(nmax)
996    common/temperature/theta(nmax),gtheta(nmax),ptheta(nmax),
997   .          dtheta(nmax),ptk3(nmax),tk3(nmax)
998    common/phase/strnph(nmax),pstrnph(nmax),dstrnph(nmax),dvf(nmax),
999   .          va(nmax),vb(nmax),vf(nmax),vp(nmax),vm(nmax),tmax(nmax)
1000   common/cool/crate,theta0,thetaf,timef
<<<PAGE 175>>>
1001   common/check/area
1002c va : austensite volume fraction
1003c vb : bainite volume fraction
1004c vf : fearlite volume fraction
1005c vp : pearlite volume fraction
1006c vm : martensite volume fraction
1007   theta0=870.
1008   do 10 i=1,nnode
1009   dvf(i)=0.
1010   strnph(i)=0.
1011   thetaf=theta(i)-273.
1012   pthetaf=ptheta(i)-273.
1013   tmax(i)=dmax1(tmax(i),theta(i))
1014   if(sfrac(i).lt.1.)then
1015   va(i)=0.
1016   vb(i)=0.
1017   vf(i)=0.
1018   vp(i)=0.
1019   vb(i)=0.
1020   vm(i)=0.
1021   pstrnph(i)=0.
1022   dstrnph(i)=0.
1023   go to 10
1024   end if
1025c finding the max temperature to ensure it up to theta0 (800)
1026c if volume fraction less than 1.e-05
1027c if max temperature not exceeds 800 C
1028c no cct diagram
1029c   if(thetaf.le.0.or.sfrac(i).le.1.e-05.or.
1030c   .  tmax(i)-273..le.theta0)then
1031   if(tmax(i)-273..le.theta0)then
1032   va(i)=0.
1033   vb(i)=0.
1034   vf(i)=0.
1035   vp(i)=1.
1036   vm(i)=0.
1037   pstrnph(i)=0.
1038   dstrnph(i)=0.
1039   go to 10
1040   end if
1041c_______________________________________________________________
1042c above 800 and has solid then all austensite
1043c heating but not totally melt
1044   if(thetaf.ge.theta0)then
1045   va(i)=1.
1046   vf(i)=0.
1047   vp(i)=0.
1048   vb(i)=0.
1049   vm(i)=0.
1050   go to 10
<<<PAGE 176>>>
1051   end if
1052c*******************************************************************
1053c real cct
1054c*******************************************************************
1055c if cooling occurs all after 800 c, standard procedure
1056   if(dtheta(i).lt.0..and.pthetaf.le.theta0.and.
1057  .thetaf.lt.theta0.and.tmax(i)-273.ge.theta0)then
1058   if(va(i).le.1.e-02)go to 10
1059c determine the cooling time
1060   crate=dtheta(i)/dtime
1061c determine the equilibrium cooling time
1062   timef=(thetaf-theta0)/crate
1063   call phase(thetaf,cva,cvf,cvp,cvb,cvm)
1064c determinte the shifted volumein fraction
1065   timef=(pthetaf-theta0)/crate
1066   call phase(pthetaf,sva,svf,svp,svb,svm)
1067   if(sva.le.1.e-010)then
1068   dv=va(i)
1069   else
1070   dv=va(i)/sva
1071   end if
1072   ddf=cvf-svf
1073   ddp=cvp-svp
1074   ddb=cvb-svb
1075   ddm=cvm-svm
1076c increment of ferrite
1077   dvf(i)=    ddf*dv
1078   vf(i)=vf(i)+ddf*dv
1079   vp(i)=vp(i)+ddp*dv
1080   vb(i)=vb(i)+ddb*dv
1081   vm(i)=vm(i)+ddm*dv
1082c remaining Austenite
1083   va(i)=1.-(vf(i)+vp(i)+vb(i)+vm(i))
1084   end if
1085c*******************************************************************
1086 10  continue
1087   return
1088   end
1089
1090
1091   subroutine phase(theta,va,vf,vp,vb,vm)
1092   implicit double precision (a-h,o-z)
1093   external xbar,ccurve,a100,a90,a50,a10,a00,bm
1094   common/cool/crate,theta0,thetaf,timef
1095   common/vcoef/power(2)
1096   character*20 area,rstatus
1097c initialize all volume fraction before determined
1098   va=0.
1099   vf=0.
1100   vp=0.
