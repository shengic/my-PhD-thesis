c This program weld.f is to solve the plane welding problem involving
c solid-fluid mixture using finite element method
c 12/21/89 by Albert Sheng rewritten from con_fem3.f
c 4/15/90 by Albert Sheng
      implicit double precision (a-h,o-z)
      parameter(nmax=225,nemax=196,nbmax=60)
      character*50 id,tpath,eppath,cctpath,coupath,pcase,matpath,nrun,
     .          nvid,pnvid,cname,epcase
      character*50 title
      character*20 cid,nstatus,switch1,switch2
      dimension fac(2*nmax,2*nmax),ipvt(2*nmax),wk(2*nmax)
      common/path/id,tpath,eppath,cctpath,coupath,pcase,matpath,nrun,
     .          nvid,pnvid,cname,epcase
      common/geometry/nnode,nelem,time,dtime,beta,nbc,nbcq,nbct,ierr
      common/temperature/theta(nmax),gtheta(nmax),ptheta(nmax),
     .          dtheta(nmax),ptk3(nmax),tk3(nmax)
      common/solid/su(2*nmax),du(2*nmax),psu(2*nmax)
      common/fluid/fv(2*nmax),cfk(2*nmax),pfk(2*nmax)
      common/matrix/sf1(2*nmax,2*nmax),sf3(2*nmax)
      common/dmp_/begin,end
      beta=0.6666666666
      ierr=1.e-10
      start=cputime(0.0)
      open(7,file='case1')
      read(7,10)title
      read(7,*)begin,end,dtime,ptime
      read(7,*)switch1,cpulim
      read(7,*)switch2,weldtime
c read in the input file name
      read(7,10)cname
      open(14,file=cname)
c read in the path indicators
      read(7,10)id
      read(7,10)tpath
c!RESTORED (A5): thesis p.62 reads eppath,epcase; listing dropped epcase, so
c!  neither bodner nor walker could ever be selected (unified 3188-3190)
      read(7,10)eppath,epcase
      read(7,10)cctpath
      read(7,10)coupath
      read(7,10)pcase
      read(7,10)matpath
10    format(a50)
c the initialization procedure
      call clearup
c read in the intermediate run indicator
c   nrun : initial run
c   nrun : intermediate run
      read(7,10)nrun
c if in intermediate run stage, get all the previous data
      if(nrun.eq.'intermediate run')call get
      if(nrun.eq.'initial run')then
c read the data file
      call sfinput
      call tinput
      end if
c open the standard output files
      if(tpath.ne.'no theta')
     .        open(8,file='theta.out')
      if(cctpath.eq.'phase'.or.id.eq.'mixed')
     .        open(9,file='fraction.out')
      if((id.eq.'mixed'.or.id.eq.'all solid').and.tpath.ne.'theta only')
     .        open(10,file='solid.out')
      if((id.eq.'mixed'.or.id.eq.'all fluid').and.tpath.ne.'theta only')
     .        open(11,file='fluid.out')
      if(eppath.eq.'thermoviscoplastic')
     .        open(12,file='inelastic.out')
      open(13,file='error.out')
      if(id.eq.'mixed')
     .        open(14,file='grow.out')
c c begin the time increment
      do 100 time=begin,end,dtime
      print*,'time',time
      write(13,*)'the current time is ',time
      niterate=1
      if(nvid.eq.'mixed')then
      ptime=dtime
      else
      ptime=1.
      end if
      if(tpath.ne.'no theta')then
c calculating the temperature field
      call temp
c output the temperature distribution
      if(abs(imod(nint(time/dtime),nint(ptime/dtime))).le.ierr)then
      call toutput
      end if
      end if
      if(tpath.eq.'theta only')go to 130
c if all phase are fluid only, no need to determine solid
      if(id.eq.'all fluid')go to 110
c ****************for solid phase******************
      call forms
c solve the system equation for solid
c subroutine for symetric matrix
      call dl2lsf(2*nnode,sf1,2*nmax,sf3,su,fac,ipvt,wk)
c solving the stress and other mechanical behaviors for solid
      call sreform
c if all phase are solid only, no need to determine fluid
      if(id.eq.'all solid'.or.nvid.eq.'all solid')go to 120
c form the system equation for fluid
c ****************for fluid phase******************
110   call formf(niterate)
c solve the system equation for fluid
      call dl2lrg(2*nnode,sf1,2*nmax,sf3,1,fv,fac,ipvt,wk)
c solving the stress and other mechanical behaviors for fluid
      call freform
c output the fluid parameter without ptime
      if(id.eq.'all fluid'.or.id.eq.'mixed')call foutput
c output the solid parameter
120   if(abs(imod(nint(time/dtime),nint(ptime/dtime))).le.ierr)then
      if(id.eq.'all solid'.or.id.eq.'mixed')call soutput
      end if
130   stop=cputime(0.0)
c check the cputime see if it exceeds 8 hours
      print*,'the cputime so far is',(stop-start)/3600.,'hours'
      if(switch1.eq.'on'.and.(stop-start)/3600.ge.cpulim)call dump
      if(switch2.eq.'on'.and.time.ge.weldtime)call dump
100   continue
      stop=cputime(0.0)
      write(13,*)'the cputime is ',(stop-start)/3600.,'hours'
      stop
      end
c
c
c
      subroutine clearup
      implicit double precision (a-h,o-z)
      parameter(nmax=225,nemax=196,nbmax=60,nint=4*nemax)
      character*50 id,tpath,eppath,cctpath,coupath,pcase,matpath,nrun,
     .          nvid,pnvid,cname,epcase
      common/path/id,tpath,eppath,cctpath,coupath,pcase,matpath,nrun,
     .          nvid,pnvid,cname,epcase
      common/fluid/fv(2*nmax),cfk(2*nmax),pfk(2*nmax)
      common/s_stress/ssigmxx(nemax,4),ssigmyy(nemax,4),
     .          ssigmxy(nemax,4),ssigmzz(nemax,4)
      common/s_strain/dstrnxx(nemax,4),dstrnyy(nemax,4),
     .          dstrnxy(nemax,4),dstrnzz(nemax,4),
     .          dstrnexx(nemax,4),dstrneyy(nemax,4),
     .          dstrnexy(nemax,4),dstrnezz(nemax,4),
     .          dstrnpxx(nemax,4),dstrnpyy(nemax,4),
     .          dstrnpxy(nemax,4),dstrnpzz(nemax,4),pwork(nemax,4)
      common/tstrain/tstrnexx(nemax,4),tstrneyy(nemax,4),
     .          tstrnexy(nemax,4),tstrnezz(nemax,4),
     .          tstrnpxx(nemax,4),tstrnpyy(nemax,4),
     .          tstrnpxy(nemax,4),tstrnpzz(nemax,4),
     .          tstrnxx(nemax,4),tstrnyy(nemax,4),
     .          tstrnxy(nemax,4),
     .          p_zone(nemax,4)
      common/back/omegaxx(nemax,4),omegayy(nemax,4),
     .          omegaxy(nemax,4),omegazz(nemax,4)
      common/f_stress/fsigmxx(nemax,4),fsigmyy(nemax,4),
     .          fsigmxy(nemax,4),fsigmzz(nemax,4)
      common/f_strain/fstrnxx(nemax,4),fstrnyy(nemax,4),
     .          fstrnxy(nemax,4),fstrnzz(nemax,4)
      common/vol_/sfrac(nmax),ffrac(nmax),sdensity(nmax),fdensity(nmax)
      common/temperature/theta(nmax),gtheta(nmax),ptheta(nmax),
     .          dtheta(nmax),ptk3(nmax),tk3(nmax)
      common/phs_/strnph(nmax),pstrnph(nmax),dstrnph(nmax),dvf(nmax),
     .          va(nmax),vb(nmax),vf(nmax),vp(nmax),vm(nmax),tmax(nmax)
      common/t/ne,inode,stemp,ftemp
      common/growth/psfrac(nmax),growth(nemax,2)
      data stemp,ftemp/5000.,5000./
      data tmax/nmax*0./
      data dvf/nmax*0./
      data fv,cfk,pfk/nmax*0.,nmax*0.,nmax*0.,nmax*0.,nmax*0.,nmax*0./
      data sdensity,fdensity/nmax*7.85e03,nmax*7.015e03/
      data ssigmzz,dstrnzz,dstrnpzz,fsigmzz,fstrnzz/
     .   nint*0.,nint*0.,nint*0. ,nint*0.,nint*0./
      data tstrnexx,tstrneyy,tstrnexy,tstrnezz,
     .  tstrnpxx,tstrnpyy,tstrnpxy,tstrnpzz/
     .   nint*0.,nint*0.,nint*0.,nint*0.,
     .   nint*0.,nint*0.,nint*0.,nint*0./
      data omegaxx,omegayy,omegaxy,omegazz/
     .   nint*0.,nint*0.,nint*0.,nint*0./
      data gtheta,ptheta,theta/nmax*300.,nmax*300.,nmax*300./
c check for inhomogeneous problem
c    data theta,gtheta,ptheta/nmax*0.,nmax*0.,nmax*0./
c check for analytical solution
c    data theta,gtheta,ptheta/nmax*0.,nmax*0.,nmax*1./
      if(id.eq.'all solid'.or.id.eq.'mixed')then
      nvid='all solid'
      pnvid='all solid'
      do 10 i=1,nmax
      sfrac(i)=1.
      ffrac(i)=0.
c!S2: psfrac must start equal to sfrac, otherwise the B1 latent-heat term
c!    dsf=(sfrac-psfrac)/dtime sees psfrac=0 at the first formt call of the
c!    first step (volume has not run yet) and injects L_f/dtime everywhere.
      psfrac(i)=1.
      va(i)=0.
      vf(i)=0.
      vp(i)=1.
      vb(i)=0.
      vm(i)=0.
10    continue
      end if
      if(id.eq.'all fluid')then
      do 20 i=1,nmax
      sfrac(i)=0.
      ffrac(i)=1.
20    continue
      end if
      return
      end
c
c
c
      subroutine get
      implicit double precision (a-h,o-z)
      parameter(nmax=225,nemax=196,nbmax=60)
      character*40 sbc(2*nmax)
      character*40 fbc(2*nmax)
      character*50 id,tpath,eppath,cctpath,coupath,pcase,matpath,nrun,
     .          nvid,pnvid,cname,epcase
      character*4 bcq(nbmax)
      common/path/id,tpath,eppath,cctpath,coupath,pcase,matpath,nrun,
     .          nvid,pnvid,cname,epcase
      common/geometry/nnode,nelem,time,dtime,beta,nbc,nbcq,nbct,ierr
      common/shp_/xcod(nmax),ycod(nmax),iel(nemax,4)
      common/temperature/theta(nmax),gtheta(nmax),ptheta(nmax),
     .          dtheta(nmax),ptk3(nmax),tk3(nmax)
      common/t_boundary/bcq,itbd(nbmax,2),valueq(nbmax,2),ielt(nbmax),
     .          valuet(nbmax)
      common/s_boundary/sbc,svalue(2*nmax)
      common/f_boundary/fbc,fvalue(2*nmax)
      common/phs_/strnph(nmax),pstrnph(nmax),dstrnph(nmax),dvf(nmax),
     .          va(nmax),vb(nmax),vf(nmax),vp(nmax),vm(nmax),tmax(nmax)
      common/solid/su(2*nmax),du(2*nmax),psu(2*nmax)
      common/fluid/fv(2*nmax),cfk(2*nmax),pfk(2*nmax)
      common/s_stress/ssigmxx(nemax,4),ssigmyy(nemax,4),
     .          ssigmxy(nemax,4),ssigmzz(nemax,4)
      common/s_strain/dstrnxx(nemax,4),dstrnyy(nemax,4),
     .          dstrnxy(nemax,4),dstrnzz(nemax,4),
     .          dstrnexx(nemax,4),dstrneyy(nemax,4),
     .          dstrnexy(nemax,4),dstrnezz(nemax,4),
     .          dstrnpxx(nemax,4),dstrnpyy(nemax,4),
     .          dstrnpxy(nemax,4),dstrnpzz(nemax,4),pwork(nemax,4)
      common/tstrain/tstrnexx(nemax,4),tstrneyy(nemax,4),
     .          tstrnexy(nemax,4),tstrnezz(nemax,4),
     .          tstrnpxx(nemax,4),tstrnpyy(nemax,4),
     .          tstrnpxy(nemax,4),tstrnpzz(nemax,4),
     .          tstrnxx(nemax,4),tstrnyy(nemax,4),
     .          tstrnxy(nemax,4),
     .          p_zone(nemax,4)
      common/f_stress/fsigmxx(nemax,4),fsigmyy(nemax,4),
     .          fsigmxy(nemax,4),fsigmzz(nemax,4)
      common/f_strain/fstrnxx(nemax,4),fstrnyy(nemax,4),
     .          fstrnxy(nemax,4),fstrnzz(nemax,4)
      common/back/omegaxx(nemax,4),omegayy(nemax,4),
     .          omegaxy(nemax,4),omegazz(nemax,4)
      common/dmp_/begin,end
      open(21,file='fem2.dump',form='unformatted')
      read(21)id,tpath,eppath,cctpath,coupath,pcase,matpath,nrun,
     .          nvid,pnvid,cname,epcase
      read(21)nnode,nelem,time,dtime,nbc,nbcq,nbct
c*********************************************
      begin=time+dtime
c*********************************************
      read(21)xcod,ycod,iel
      read(21)theta,gtheta,ptheta,dtheta,ptk3
      read(21)bcq,itbd,ielt,valuet
      read(21)strnph,pstrnph,dstrnph,dvf,va,vb,vf,vp,vm,tmax
      read(21)sbc,svalue,fbc,fvalue
      read(21)du,psu
      read(21)fv,cfk,pfk
      read(21)ssigmxx,ssigmyy,ssigmxy,ssigmzz
      read(21)dstrnxx,dstrnyy,dstrnxy,dstrnzz,
     .      dstrnexx,dstrneyy,dstrnexy,dstrnezz,
     .      dstrnpxx,dstrnpyy,dstrnpxy,dstrnpzz,pwork
      read(21)tstrnexx,tstrneyy,tstrnexy,tstrnezz,
     .      tstrnpxx,tstrnpyy,tstrnpxy,tstrnpzz,
     .      tstrnxx,tstrnyy,tstrnxy
      read(21)fsigmxx,fsigmyy,fsigmxy,fsigmzz
      read(21)fstrnxx,fstrnyy,fstrnxy,fstrnzz
      read(21)omegaxx,omegayy,omegaxy,omegazz
      close (21)
      return
      end
c
c
      subroutine sfinput
      implicit double precision (a-h,o-z)
      parameter(nmax=225,nemax=196,nbmax=60)
      character*40 sbc(2*nmax)
      character*40 fbc(2*nmax)
      common/geometry/nnode,nelem,time,dtime,beta,nbc,nbcq,nbct,ierr
      common/shp_/xcod(nmax),ycod(nmax),iel(nemax,4)
      common/s_boundary/sbc,svalue(2*nmax)
      common/f_boundary/fbc,fvalue(2*nmax)
c read the total number of the node
      read(14,*)nnode
c read the x and y coordinates for each node
c depth already changed
      do 10 i=1,nnode
      read(14,*)k,x,y
      xcod(k)=x
      ycod(k)=y
10    continue
c read the total number of element
      read(14,*)nelem
c read the order of the elemenet
      do 20 i=1,nelem
      read(14,*)k,iel(k,1),iel(k,2),iel(k,3),iel(k,4)
20    continue
c read the total number of boundary node
      read(14,*)nbc
c read the boundary conditions for every prescribed nodes
c bc=0 solid displacement or fluid velocities prescribed
c bc=1 solid forces fluid forces prescribed
c initially the boundary condition only given by solid phase
c value give boundary conditions
      do 30 i=1,nbc
      read(14,*)k,nsbcx,svalue(2*k-1),nsbcy,svalue(2*k ),
     .          nfbcx,fvalue(2*k-1),nfbcy,fvalue(2*k )
      if(nsbcx.eq.1)sbc(2*k-1)='x solid force prescribed'
      if(nsbcx.eq.0)sbc(2*k-1)='x solid displ prescribed'
      if(nsbcy.eq.1)sbc(2*k )='y solid force prescribed'
      if(nsbcy.eq.0)sbc(2*k )='y solid displ prescribed'
      if(nfbcx.eq.1)fbc(2*k-1)='x fluid force prescribed'
      if(nfbcx.eq.0)fbc(2*k-1)='x fluid velocity prescribed'
      if(nfbcy.eq.1)fbc(2*k )='y fluid force prescribed'
      if(nfbcy.eq.0)fbc(2*k )='y fluid velocity prescribed'
30    continue
      return
      end
c
c
      subroutine tinput
      implicit double precision (a-h,o-z)
      parameter(nmax=225,nemax=196,nbmax=60)
      character*4 bcq(nbmax)
      common/weld/qmax,rb,v,z0
      common/geometry/nnode,nelem,time,dtime,beta,nbc,nbcq,nbct,ierr
      common/t_boundary/bcq,itbd(nbmax,2),valueq(nbmax,2),ielt(nbmax),
     .          valuet(nbmax)
c read the coefficient of conductivity in m-kg unit
      read(14,*)qmax,rb,v,z0
c read the total number of boundary element for heat flux
c including convection and radiation
      read(14,*)nbcq
c read the boundary conditions for every prescribed nodes
c value give boundary conditions
c note that leave the boundary condition of temperature prescribed
c at the last
c because the changing of the row and column is taken after all
c matrics are calculated
      do 30 i=1,nbcq
      read(14,*)k,itbd(k,1),itbd(k,2),nbd,valueq(k,1),valueq(k,2)
      if(nbd.eq.1)bcq(k)='heat'
      if(nbd.eq.2)bcq(k)='radi'
      if(nbd.eq.3)bcq(k)='weld'
      if(nbd.eq.4)bcq(k)='butt'
30    continue
c read the total number of the boundary conditions for temperature
c prescribed
      read(14,*)nbct
c read the boundary condition where temperature is prescribed only
      do 40 i=1,nbct
c bc=0 temperature prescribed
      read(14,*)k,ielt(i),valuet(i)
40    continue
      return
      end
c
c
      subroutine temp
      implicit double precision (a-h,o-z)
      common/s2frz/sfrac0(225)
      common/vol_/sfrac(225),ffrac(225),sdensity(225),fdensity(225)
      parameter(nmax=225,nemax=196,nbmax=60)
      dimension fac(2*nmax,2*nmax),ipvt(2*nmax),wk(2*nmax)
      character*50 id,tpath,eppath,cctpath,coupath,pcase,matpath,nrun,
     .          nvid,pnvid,cname,epcase
      character*20 cid,nstatus
      common/path/id,tpath,eppath,cctpath,coupath,pcase,matpath,nrun,
     .          nvid,pnvid,cname,epcase
      common/geometry/nnode,nelem,time,dtime,beta,nbc,nbcq,nbct,ierr
      common/temperature/theta(nmax),gtheta(nmax),ptheta(nmax),
     .          dtheta(nmax),ptk3(nmax),tk3(nmax)
      common/matrix/sf1(2*nmax,2*nmax),sf3(2*nmax)
      cid='check temperature'
      niterate=1
c determine the heat flux on the welding surface
      call moveheat
c!S2 (B1 fix): freeze the solid fraction of the previous converged step so the
c!    fusion latent heat is (sfrac-sfrac0)/dtime, not the iterate-to-iterate change
      do 6 i=1,nnode
      sfrac0(i)=sfrac(i)
6     continue
c format the matrix for solving the temperature
10    call formt
c temperarily store theta to gtheta
      do 5 i=1,nnode
      gtheta(i)=theta(i)
5     continue
c if tpath = 'theta only' no need to check subroutine
      if(id.eq.'all fluid')then
      call dl2lrg(nnode,sf1,2*nmax,sf3,1,theta,fac,ipvt,wk)
      go to 20
      end if
c calculating the volume fractions
      if(id.eq.'mixed')call volume
      if(nvid.eq.'all fluid')go to 20
c calculating volume fraction of phase transformation
      if(cctpath.eq.'phase')call cctdiag
20    call dl2lrg(nnode,sf1,2*nmax,sf3,1,gtheta,fac,ipvt,wk)
      call chcek(cid,nstatus,niterate)
      if(nstatus.eq.'diverge')go to 10
c if converge reform the temperature parameters
      call treform
      return
      end
c
c
c
      subroutine moveheat
      implicit double precision (a-h,o-z)
      parameter(nmax=225,nemax=196,nbmax=60)
      character*4 bcq(nbmax)
      common/geometry/nnode,nelem,time,dtime,beta,nbc,nbcq,nbct,ierr
      common/shp_/xcod(nmax),ycod(nmax),iel(nemax,4)
      common/t_boundary/bcq,itbd(nbmax,2),valueq(nbmax,2),ielt(nbmax),
     .          valuet(nbmax)
      common/weld/qmax,rb,v,z0
      do 10 i=1,nbcq
c on the welding surface, determine the heat flux
      if(bcq(i).eq.'weld')then
      valueq(i,1)=qlaser(xcod(itbd(i,1)),ycod(itbd(i,1)),time)
      valueq(i,2)=qlaser(xcod(itbd(i,2)),ycod(itbd(i,2)),time)
      end if
10    continue
      return
      end
c
c
      function qlaser(x,y,time)
      implicit double precision (a-h,o-z)
      common/weld/qmax,rb,v,z0
c assume the center of the heat source is moving on (x0,y0,z0)
      x0=0.
      y0=0.
      weldtime=time
      z=z0-v*weldtime
      rr=(x-x0)*(x-x0)+(y-y0)*(y-y0)+(z*z)
      qlaser=qmax/(2.*3.14159*rb*rb)*exp(-rr/(2.*rb*rb))
      return
      end
c
c
c
      subroutine formt
      implicit double precision (a-h,o-z)
      common/s2frz/sfrac0(225)
      parameter(nmax=225,nemax=196,nbmax=60)
      dimension sf2(nmax,nmax)
      character*50 id,tpath,eppath,cctpath,coupath,pcase,matpath,nrun,
     .          nvid,pnvid,cname,epcase
      character*4 bcq(nbmax)
      common/path/id,tpath,eppath,cctpath,coupath,pcase,matpath,nrun,
     .          nvid,pnvid,cname,epcase
      common/weld/qmax,rb,v,z0
      common/geometry/nnode,nelem,time,dtime,beta,nbc,nbcq,nbct,ierr
      common/shp_/xcod(nmax),ycod(nmax),iel(nemax,4)
      common/temperature/theta(nmax),gtheta(nmax),ptheta(nmax),
     .          dtheta(nmax),ptk3(nmax),tk3(nmax)
      common/t_boundary/bcq,itbd(nbmax,2),valueq(nbmax,2),ielt(nbmax),
     .          valuet(nbmax)
      common/solid/su(2*nmax),du(2*nmax),psu(2*nmax)
      common/fluid/fv(2*nmax),cfk(2*nmax),pfk(2*nmax)
      common/matrix/sf1(2*nmax,2*nmax),sf3(2*nmax)
      common/vol_/sfrac(nmax),ffrac(nmax),sdensity(nmax),fdensity(nmax)
      common/phs_/strnph(nmax),pstrnph(nmax),dstrnph(nmax),dvf(nmax),
     .          va(nmax),vb(nmax),vf(nmax),vp(nmax),vm(nmax),tmax(nmax)
      common/s_stress/ssigmxx(nemax,4),ssigmyy(nemax,4),
     .          ssigmxy(nemax,4),ssigmzz(nemax,4)
      common/s_strain/dstrnxx(nemax,4),dstrnyy(nemax,4),
     .          dstrnxy(nemax,4),dstrnzz(nemax,4),
     .          dstrnexx(nemax,4),dstrneyy(nemax,4),
     .          dstrnexy(nemax,4),dstrnezz(nemax,4),
     .          dstrnpxx(nemax,4),dstrnpyy(nemax,4),
     .          dstrnpxy(nemax,4),dstrnpzz(nemax,4),pwork(nemax,4)
      common/f_stress/fsigmxx(nemax,4),fsigmyy(nemax,4),
     .          fsigmxy(nemax,4),fsigmzz(nemax,4)
      common/f_strain/fstrnxx(nemax,4),fstrnyy(nemax,4),
     .          fstrnxy(nemax,4),fstrnzz(nemax,4)
      common/t_link/vpwork(4),flwork(4),sdists(4),svx(4),svy(4),
     .          fvx(4),fvy(4),sk1(4,4),sk2(4,4),source(4),sk3(4,4)
      common/rada/rad(2,2),rad0(2)
      common/hot/heat(2)
c!RESTORED (B1): rate of change of solid fraction for fusion latent heat
      common/growth/psfrac(nmax),growth(nemax,2)
      dimension dsf(nmax)
c initialize the matrics
      do 10 j=1,nnode
      do 20 i=1,nnode
      sf1(i,j)=0.
      sf2(i,j)=0.
20    continue
      sf3(j)=0.
      tk3(j)=0.
      dsf(j)=0.
      if(id.eq.'mixed')dsf(j)=(sfrac(j)-sfrac0(j))/dtime
10    continue
      do 50 ne=1,nelem
      ip1=iel(ne,1)
      ip2=iel(ne,2)
      ip3=iel(ne,3)
      ip4=iel(ne,4)
c determine the solid velocity
      svx(1)=du(2*ip1-1)/dtime
      svy(1)=du(2*ip1  )/dtime
      svx(2)=du(2*ip2-1)/dtime
      svy(2)=du(2*ip2  )/dtime
      svx(3)=du(2*ip3-1)/dtime
      svy(3)=du(2*ip3  )/dtime
      svx(4)=du(2*ip4-1)/dtime
      svy(4)=du(2*ip4  )/dtime
c determine the total velocity
      fvx(1)=fv(2*ip1-1)
      fvy(1)=fv(2*ip1  )
      fvx(2)=fv(2*ip2-1)
      fvy(2)=fv(2*ip2  )
      fvx(3)=fv(2*ip3-1)
      fvy(3)=fv(2*ip3  )
      fvx(4)=fv(2*ip4-1)
      fvy(4)=fv(2*ip4  )
      if (coupath.eq.'no coupling')go to 55
c determine the coupling terms
c plastic work terms for solid in the integrating points
      vpwork(1)=(ssigmxx(ne,1)*dstrnpxx(ne,1)/dtime+
     .          ssigmyy(ne,1)*dstrnpyy(ne,1)/dtime+
     .       2.*ssigmxy(ne,1)*dstrnpxy(ne,1)/dtime+
     .          ssigmzz(ne,1)*dstrnpzz(ne,1)/dtime)*1.e06
      vpwork(2)=(ssigmxx(ne,2)*dstrnpxx(ne,2)/dtime+
     .          ssigmyy(ne,2)*dstrnpyy(ne,2)/dtime+
     .       2.*ssigmxy(ne,2)*dstrnpxy(ne,2)/dtime+
     .          ssigmzz(ne,2)*dstrnpzz(ne,2)/dtime)*1.e06
      vpwork(3)=(ssigmxx(ne,3)*dstrnpxx(ne,3)/dtime+
     .          ssigmyy(ne,3)*dstrnpyy(ne,3)/dtime+
     .       2.*ssigmxy(ne,3)*dstrnpxy(ne,3)/dtime+
     .          ssigmzz(ne,3)*dstrnpzz(ne,3)/dtime)*1.e06
      vpwork(4)=(ssigmxx(ne,4)*dstrnpxx(ne,4)/dtime+
     .          ssigmyy(ne,4)*dstrnpyy(ne,4)/dtime+
     .       2.*ssigmxy(ne,4)*dstrnpxy(ne,4)/dtime+
     .          ssigmzz(ne,4)*dstrnpzz(ne,4)/dtime)*1.e06
c dialation strain rate for solid in the integrating points
c change to dilation stress rate
      sdists(1)=(dstrnexx(ne,1)+dstrneyy(ne,1)+dstrnezz(ne,1))/dtime*1.e06
      sdists(2)=(dstrnexx(ne,2)+dstrneyy(ne,2)+dstrnezz(ne,2))/dtime*1.e06
      sdists(3)=(dstrnexx(ne,3)+dstrneyy(ne,3)+dstrnezz(ne,3))/dtime*1.e06
      sdists(4)=(dstrnexx(ne,4)+dstrneyy(ne,4)+dstrnezz(ne,4))/dtime*1.e06
c work done by fluid in the integrating points
      flwork(1)=fsigmxx(ne,1)*fstrnxx(ne,1)+
     .          fsigmyy(ne,1)*fstrnyy(ne,1)+
     .       2.*fsigmxy(ne,1)*fstrnxy(ne,1)
      flwork(2)=fsigmxx(ne,2)*fstrnxx(ne,2)+
     .          fsigmyy(ne,2)*fstrnyy(ne,2)+
     .       2.*fsigmxy(ne,2)*fstrnxy(ne,2)
      flwork(3)=fsigmxx(ne,3)*fstrnxx(ne,3)+
     .          fsigmyy(ne,3)*fstrnyy(ne,3)+
     .       2.*fsigmxy(ne,3)*fstrnxy(ne,3)
      flwork(4)=fsigmxx(ne,4)*fstrnxx(ne,4)+
     .          fsigmyy(ne,4)*fstrnyy(ne,4)+
     .       2.*fsigmxy(ne,4)*fstrnxy(ne,4)
55    call tshape(xcod(ip1),ycod(ip1),xcod(ip2),ycod(ip2),
     .       xcod(ip3),ycod(ip3),xcod(ip4),ycod(ip4),
     .       sdensity(ip1),fdensity(ip1),sdensity(ip2),
     .       fdensity(ip2),sdensity(ip3),fdensity(ip3),
     .       sdensity(ip4),fdensity(ip4),
     .       theta(ip1),theta(ip2),theta(ip3),theta(ip4),
     .       sfrac(ip1),sfrac(ip2),sfrac(ip3),sfrac(ip4),
     .       ffrac(ip1),ffrac(ip2),ffrac(ip3),ffrac(ip4),
     .       dvf(ip1)/dtime,dvf(ip2)/dtime,dvf(ip3)/dtime,dvf(ip4)/dtime,
     .       dsf(ip1),dsf(ip2),dsf(ip3),dsf(ip4))
      do 70 i=1,4
      tk3(iel(ne,i))=tk3(iel(ne,i))+source(i)
      do 80 j=1,4
      sf1(iel(ne,i),iel(ne,j))=sf1(iel(ne,i),iel(ne,j))+sk1(i,j)
      sf2(iel(ne,i),iel(ne,j))=sf2(iel(ne,i),iel(ne,j))+sk2(i,j)+sk3(i,j)
80    continue
70    continue
50    continue
c calculate and add the boundary condition
      do 100 i=1,nbcq
      heat(1)=0.
c!RESTORED (A4): second line was a duplicate heat(1)=0.
      heat(2)=0.
      rad(1,1)=0.
      rad(1,2)=0.
      rad(2,1)=0.
      rad(2,2)=0.
      rad0(1)=0.
      rad0(2)=0.
c calculate the heat input boundary conditions
      if(bcq(i).eq.'heat'.or.bcq(i).eq.'weld')then
      call heatbd(xcod(itbd(i,1)),ycod(itbd(i,1)),
     .          xcod(itbd(i,2)),ycod(itbd(i,2)),
     .          valueq(i,1),valueq(i,2))
      tk3(itbd(i,1))=tk3(itbd(i,1))+heat(1)
      tk3(itbd(i,2))=tk3(itbd(i,2))+heat(2)
      end if
c setting the heat conduction for hc* on the buttom
      if(bcq(i).eq.'butt')then
      call radb(xcod(itbd(i,1)),ycod(itbd(i,1)),
     .       xcod(itbd(i,2)),ycod(itbd(i,2)),
     .       theta(itbd(i,1)),theta(itbd(i,2)),
     .       sfrac(itbd(i,1)),sfrac(itbd(i,2)),
     .       ffrac(itbd(i,1)),ffrac(itbd(i,2)))
      else
c heat conduction for air. Any boundary except butt will subject
c air cooling
c set up a switch for air cooling only after heat source passed
      if(abs(xcod(itbd(i,1))).gt.1.e-10.and.
     . abs(xcod(itbd(i,2))).gt.1.e-10)then
      call radi(xcod(itbd(i,1)),ycod(itbd(i,1)),
     .       xcod(itbd(i,2)),ycod(itbd(i,2)),
     .       theta(itbd(i,1)),theta(itbd(i,2)),
     .       sfrac(itbd(i,1)),sfrac(itbd(i,2)),
     .       ffrac(itbd(i,1)),ffrac(itbd(i,2)))
      end if
      end if
      sf2(itbd(i,1),itbd(i,1))=sf2(itbd(i,1),itbd(i,1))+rad(1,1)
      sf2(itbd(i,1),itbd(i,2))=sf2(itbd(i,1),itbd(i,2))+rad(1,2)
      sf2(itbd(i,2),itbd(i,1))=sf2(itbd(i,2),itbd(i,1))+rad(2,1)
      sf2(itbd(i,2),itbd(i,2))=sf2(itbd(i,2),itbd(i,2))+rad(2,2)
      tk3(itbd(i,1))=tk3(itbd(i,1))+rad0(1)
      tk3(itbd(i,2))=tk3(itbd(i,2))+rad0(2)
100   continue
      do 130 i=1,nnode
      do 131 j=1,nnode
      sf3(i)=sf3(i)+(sf1(i,j)-(1.-beta)*dtime*sf2(i,j))*ptheta(j)
      sf1(i,j)=sf1(i,j)+beta*dtime*sf2(i,j)
131   continue
      sf3(i)=sf3(i)+
     .(beta*tk3(i)+(1.-beta)*ptk3(i))*dtime
130   continue
c change the global matrix by putting the temperature boundary conditions
      do 110 i=1,nbct
      do 120 j=1,nnode
      if(ielt(i).eq.j)then
c using general fem stradge
      sf1(j,j)=1.
      sf3(ielt(i))=valuet(i)
      else
      sf3(j)=sf3(j)-sf1(j,ielt(i))*valuet(i)
      sf1(j,ielt(i))=0.
      sf1(ielt(i),j)=0.
      end if
120   continue
110   continue
      return
      end
c
c
      subroutine tshape(x1,y1,x2,y2,x3,y3,x4,y4,
     .          sd1,fd1,sd2,fd2,sd3,fd3,sd4,fd4,
     .          th1,th2,th3,th4,
     .          sf1,sf2,sf3,sf4,ff1,ff2,ff3,ff4,
     .          dvf1,dvf2,dvf3,dvf4,dsf1,dsf2,dsf3,dsf4)
      implicit double precision (a-h,o-z)
      common/t_link/vpwork(4),flwork(4),sdists(4),svx(4),svy(4),
     .          fvx(4),fvy(4),sk1(4,4),sk2(4,4),source(4),sk3(4,4)
      common/tconst/scond,fcond,scv,fcv,convection
      dimension x(4),y(4),xi(2),eta(2),vjn(2,2),derin(2,4),shapn(4),
     .       b(2,4),tmat1(4,2)
      common/sconst/emode(3,3),rmu,rlambda,e,poisson,bulk,expcof
      character*15 pcase
      data xi   / -0.57735026,0.57735026/
      data eta  / -0.57735026,0.57735026/
      x(1)=x1
      y(1)=y1
      x(2)=x2
      y(2)=y2
      x(3)=x3
      y(3)=y3
      x(4)=x4
      y(4)=y4
c initialize
      do 10 j=1,4
      do 20 i=1,4
      sk1(i,j)=0.
      sk2(i,j)=0.
      sk3(i,j)=0.
20    continue
      svx(j)=0.
      svy(j)=0.
      source(j)=0.
10    continue
      do 30 ixi=1,2
      do 40 ieta=1,2
c define the order of the internal point
      if(ixi.eq.1.and.ieta.eq.1)kk=1
      if(ixi.eq.2.and.ieta.eq.1)kk=2
      if(ixi.eq.2.and.ieta.eq.2)kk=3
      if(ixi.eq.1.and.ieta.eq.2)kk=4
c define the shape function in an usual way
      shapn(1)=(1.-xi(ixi))*(1.-eta(ieta))/4.
      shapn(2)=(1.+xi(ixi))*(1.-eta(ieta))/4.
      shapn(3)=(1.+xi(ixi))*(1.+eta(ieta))/4.
      shapn(4)=(1.-xi(ixi))*(1.+eta(ieta))/4.
c interpolating the coordinate
      xx=shapn(1)*x(1)+shapn(2)*x(2)+shapn(3)*x(3)+shapn(4)*x(4)
      yy=shapn(1)*y(1)+shapn(2)*y(2)+shapn(3)*y(3)+shapn(4)*y(4)
c interpolating the volume fraciton of the solid phase
      svolume=sf1*shapn(1)+sf2*shapn(2)+
     .       sf3*shapn(3)+sf4*shapn(4)
c interpolating the volume fraciton of the liquid phase
      fvolume=ff1*shapn(1)+ff2*shapn(2)+
     .       ff3*shapn(3)+ff4*shapn(4)
c interpolating the solid density
      sdensity=sd1*shapn(1)+sd2*shapn(2)+
     .       sd3*shapn(3)+sd4*shapn(4)
c interpolating the liquid density
      fdensity=fd1*shapn(1)+fd2*shapn(2)+
     .       fd3*shapn(3)+fd4*shapn(4)
c interpolating the total density
      density=
     . (sf1*sd1+ff1*fd1)*shapn(1)+(sf2*sd2+ff2*fd2)*shapn(2)+
     . (sf3*sd3+ff3*fd3)*shapn(3)+(sf4*sd4+ff4*fd4)*shapn(4)
c interpolating the temperature according to the nodal temperature
      thetaint=th1*shapn(1)+th2*shapn(2)+
     .       th3*shapn(3)+th4*shapn(4)
      call thermo(thetaint)
      expcof=1.17e-05
      call smodulus(thetaint,0.,0.)
c determine the conductivity
      conduct=svolume*scond+fvolume*fcond
c determine the rho c
      rouc=
     . (sf1*sd1*scv+ff1*fd1*fcv)*shapn(1)+
     . (sf2*sd2*scv+ff2*fd2*fcv)*shapn(2)+
     . (sf3*sd3*scv+ff3*fd3*fcv)*shapn(3)+
     . (sf4*sd4*scv+ff4*fd4*fcv)*shapn(4)
c interpolating the fluid velocity - solid velocity
      dsfvx=(fvx(1)-svx(1)*sf1)*shapn(1)+(fvx(2)-svx(2)*sf2)*shapn(2)+
     .     (fvx(3)-svx(3)*sf3)*shapn(3)+(fvx(4)-svx(4)*sf4)*shapn(4)
      dsfvy=(fvy(1)-svy(1)*sf1)*shapn(1)+(fvy(2)-svy(2)*sf2)*shapn(2)+
     .     (fvy(3)-svy(3)*sf3)*shapn(3)+(fvy(4)-svy(4)*sf4)*shapn(4)
c the derivatives using usual shape functions
      derin(1,1)=-(1.-eta(ieta))/4.
      derin(1,2)= (1.-eta(ieta))/4.
      derin(1,3)= (1.+eta(ieta))/4.
      derin(1,4)=-(1.+eta(ieta))/4.
c
      derin(2,1)=-(1.-xi(ixi))/4.
      derin(2,2)=-(1.+xi(ixi))/4.
      derin(2,3)= (1.+xi(ixi))/4.
      derin(2,4)= (1.-xi(ixi))/4.
c initilize the jacobian matrix
      do 50 i=1,2
      do 60 j=1,2
      vjn(i,j)=0.
60    continue
50    continue
c define jacobian components
      do 100 nn=1,4
c jacobian of usual shape functions
      vjn(1,1)=vjn(1,1)+derin(1,nn)*x(nn)
      vjn(1,2)=vjn(1,2)+derin(1,nn)*y(nn)
      vjn(2,1)=vjn(2,1)+derin(2,nn)*x(nn)
      vjn(2,2)=vjn(2,2)+derin(2,nn)*y(nn)
100   continue
c calculate the jacobian
      vjacon=vjn(1,1)*vjn(2,2)-vjn(1,2)*vjn(2,1)
      dn1x= (derin(1,1)*vjn(2,2)-derin(2,1)*vjn(1,2))/vjacon
      dn2x= (derin(1,2)*vjn(2,2)-derin(2,2)*vjn(1,2))/vjacon
      dn3x= (derin(1,3)*vjn(2,2)-derin(2,3)*vjn(1,2))/vjacon
      dn4x= (derin(1,4)*vjn(2,2)-derin(2,4)*vjn(1,2))/vjacon
      dn1y=(-derin(1,1)*vjn(2,1)+derin(2,1)*vjn(1,1))/vjacon
      dn2y=(-derin(1,2)*vjn(2,1)+derin(2,2)*vjn(1,1))/vjacon
      dn3y=(-derin(1,3)*vjn(2,1)+derin(2,3)*vjn(1,1))/vjacon
      dn4y=(-derin(1,4)*vjn(2,1)+derin(2,4)*vjn(1,1))/vjacon
      b(1,1)=dn1x
      b(1,2)=dn2x
      b(1,3)=dn3x
      b(1,4)=dn4x
c
      b(2,1)=dn1y
      b(2,2)=dn2y
      b(2,3)=dn3y
      b(2,4)=dn4y
c determine the matrix assicoated with convection term
      tmat1(1,1)=shapn(1)*dsfvx*fdensity*fcv*fvolume
      tmat1(1,2)=shapn(1)*dsfvy*fdensity*fcv*fvolume
      tmat1(2,1)=shapn(2)*dsfvx*fdensity*fcv*fvolume
      tmat1(2,2)=shapn(2)*dsfvy*fdensity*fcv*fvolume
      tmat1(3,1)=shapn(3)*dsfvx*fdensity*fcv*fvolume
      tmat1(3,2)=shapn(3)*dsfvy*fdensity*fcv*fvolume
      tmat1(4,1)=shapn(4)*dsfvx*fdensity*fcv*fvolume
      tmat1(4,2)=shapn(4)*dsfvy*fdensity*fcv*fvolume
c determine the total work terms
      qlatent=(shapn(1)*dvf1+shapn(2)*dvf2+shapn(3)*dvf3+shapn(4)*dvf4)*
     .       6.6108e09*vjacon
c!RESTORED (B1): fusion latent heat, L_f = 119.624 J/mm3 (thesis p.37) -> 1.19624e11 J/m3;
c!  solid fraction decreasing (melting) absorbs heat, increasing (freezing) releases it
      qlatent=qlatent+
     .  (shapn(1)*dsf1+shapn(2)*dsf2+shapn(3)*dsf3+shapn(4)*dsf4)*
     .       0.0d0*vjacon
      work=(svolume*(vpwork(kk)-3.*bulk*sdists(kk)*expcof*thetaint)+
     .    fvolume*flwork(kk))*vjacon
      twork=work+qlatent
      source(1)=source(1)+shapn(1)*twork
      source(2)=source(2)+shapn(2)*twork
      source(3)=source(3)+shapn(3)*twork
      source(4)=source(4)+shapn(4)*twork
      do 200 i=1,4
      do 210 j=1,4
c calculate the matrix associated with time derivative term
      sk1(i,j)=sk1(i,j)+rouc*shapn(i)*shapn(j)*vjacon
      do 220 k=1,2
      sk2(i,j)=sk2(i,j)+conduct*b(k,i)*b(k,j)*vjacon
      sk3(i,j)=sk3(i,j)+   tmat1(i,k)*b(k,j)*vjacon
220   continue
210   continue
200   continue
40    continue
30    continue
      return
      end
c
c
      subroutine heatbd(x1,y1,x2,y2,value1,value2)
      implicit double precision (a-h,o-z)
      dimension xi(2)
      common/hot/heat(2)
      data xi   / -0.57735026,0.57735026/
c initialize the matrics
      heat(1)=0.
      heat(2)=0.
c calculate the jacobian (half of the total length)
      vjacob=sqrt((x1-x2)**2+(y1-y2)**2)/2.
      do 30 ixi=1,2
      w1=(1.-xi(ixi))/2.
      w2=(1.+xi(ixi))/2.
      qvalue=value1*(1.-xi(ixi))/2.+value2*(1.+xi(ixi))/2.
      heat(1)=heat(1)+qvalue*w1*vjacob
      heat(2)=heat(2)+qvalue*w2*vjacob
30    continue
      return
      end
c
c
      subroutine radb(x1,y1,x2,y2,t1,t2,s1,s2,f1,f2)
      implicit double precision (a-h,o-z)
      dimension xi(2)
      common/rada/rad(2,2),rad0(2)
      data xi   / -0.57735026,0.57735026/
      rad0(1)=0.
      rad0(2)=0.
      rad(1,1)=0.
      rad(1,2)=0.
      rad(2,1)=0.
      rad(2,2)=0.
c calculate the jacobian (half of the total length)
      vjacob=sqrt((x1-x2)**2+(y1-y2)**2)/2.
      do 30 ixi=1,2
      shp1=(1.-xi(ixi))/2.
      shp2=(1.+xi(ixi))/2.
c interpolate the temperature and volume fraction
      theta=t1*shp1+t2*shp2
      svolume=s1*shp1+s2*shp2
      fvolume=f1*shp1+f2*shp2
c radiation for the surface area
c    call thermo(theta)
c### change buttom to be air cooling
c    coefrad=2904.63
      coefrad=48.41
      rad(1,1)=rad(1,1)+coefrad*shp1*shp1*vjacob
      rad(1,2)=rad(1,2)+coefrad*shp1*shp2*vjacob
      rad(2,1)=rad(2,1)+coefrad*shp2*shp1*vjacob
      rad(2,2)=rad(2,2)+coefrad*shp2*shp2*vjacob
c radiation for the ambiant temperature
      rad0(1)=rad0(1)+coefrad*shp1*300.*vjacob
      rad0(2)=rad0(2)+coefrad*shp2*300.*vjacob
30    continue
      return
      end
c
      subroutine radi(x1,y1,x2,y2,t1,t2,s1,s2,f1,f2)
      implicit double precision (a-h,o-z)
      dimension xi(2)
      common/rada/rad(2,2),rad0(2)
      common/tconst/scond,fcond,scv,fcv,convection
      data xi   / -0.57735026,0.57735026/
      rad0(1)=0.
      rad0(2)=0.
      rad(1,1)=0.
      rad(1,2)=0.
      rad(2,1)=0.
      rad(2,2)=0.
c calculate the jacobian (half of the total length)
      vjacob=sqrt((x1-x2)**2+(y1-y2)**2)/2.
      do 30 ixi=1,2
      shp1=(1.-xi(ixi))/2.
      shp2=(1.+xi(ixi))/2.
c interpolate the temperature and volume fraction
      theta=t1*shp1+t2*shp2
      svolume=s1*shp1+s2*shp2
      fvolume=f1*shp1+f2*shp2
c radiation for the surface area
      call thermo(theta)
c emissivity pi=0.79 from Li
      pi=0.79
c radiation for the surface area
      rad(1,1)=rad(1,1)+convection*shp1*shp1*vjacob+
     . (pi*5.67e-8*(theta+300.)*(theta**2+300.**2))*shp1*shp1*vjacob
      rad(1,2)=rad(1,2)+convection*shp1*shp2*vjacob+
     . (pi*5.67e-8*(theta+300.)*(theta**2+300.**2))*shp1*shp2*vjacob
      rad(2,1)=rad(2,1)+convection*shp2*shp1*vjacob+
     . (pi*5.67e-8*(theta+300.)*(theta**2+300.**2))*shp2*shp1*vjacob
      rad(2,2)=rad(2,2)+convection*shp2*shp2*vjacob+
     . (pi*5.67e-8*(theta+300.)*(theta**2+300.**2))*shp2*shp2*vjacob
c emissivity pi=0.79 from Li
      pi=0.79
c Stefan-Boltzmann constant 5.67 e-8 W/m2 K4
      rad0(1)=rad0(1)+convection*shp1*300.*vjacob+300.*
     . (pi*5.67e-8*(theta+300.)*(theta**2+300.**2))*shp1*vjacob
      rad0(2)=rad0(2)+convection*shp2*300.*vjacob+300.*
     . (pi*5.67e-8*(theta+300.)*(theta**2+300.**2))*shp2*vjacob
30    continue
      return
      end
c
c
c
c
      subroutine volume
      implicit double precision (a-h,o-z)
      parameter(nmax=225,nemax=196,nbmax=60)
      character*50 id,tpath,eppath,cctpath,coupath,pcase,matpath,nrun,
     .          nvid,pnvid,cname,epcase
      common/path/id,tpath,eppath,cctpath,coupath,pcase,matpath,nrun,
     .          nvid,pnvid,cname,epcase
      common/temperature/theta(nmax),gtheta(nmax),ptheta(nmax),
     .          dtheta(nmax),ptk3(nmax),tk3(nmax)
      common/vol_/sfrac(nmax),ffrac(nmax),sdensity(nmax),fdensity(nmax)
      common/growth/psfrac(nmax),growth(nemax,2)
      common/geometry/nnode,nelem,time,dtime,beta,nbc,nbcq,nbct,ierr
      common/t/ne,inode,stemp,ftemp
c set up the carbon content
      data x/.19/
c    data x/.3/
c set up the upper and lower limit of the phase diagram
      data theta1,theta2,dtheta0,a,b/1535.,1130.,-405.,1.7,4.3/
c determine the upper limit of the transition temperature
      ftemp=theta1+x/b*dtheta0
c determine the lower limit of the transition temperature
      stemp=theta1+x/a*dtheta0
c initialize the volume fraction indicator
      nsum=0
c replace the previous status
      pnvid=nvid
      nvid='all solid'
      do 10 i=1,nnode
c store the previous fraction to psfrac
      psfrac(i)=sfrac(i)
c calculating the density of the solid phase kg/m3
      sdensity(i)=7.85e03
c is set to be room temperature
      thetax=theta(i)-273.
c calculating the density of the fluid phase kg/m3
      if(theta(i)-273..ge.1130.)then
      if(thetax.gt.5000.)then
      fdensity(i)=3.955e3
      else
      fdensity(i)=(7.015-(thetax-1535.)*0.883e-03)*1000.
      end if
      else
      fdensity(i)=sdensity(i)
      end if
c if the temperature larger than 1535. all become fluid
      if(thetax.gt.1535.)then
      ffrac(i)=1.
      sfrac(i)=0.
      end if
c if the temperature smaller than 1130. all become solid
      if(thetax.lt.1130.)then
      ffrac(i)=0.
      sfrac(i)=1.
      end if
c if in between calculating by phase diagram
      if(thetax.ge.1130..and.thetax.le.1535.)then
c calculating the weight fraction of c in solid
      sx=(thetax-theta1)/dtheta0*a
c calculating the weight fraction of c in liquid
      fx=(thetax-theta1)/dtheta0*b
c if the x is inside the rage
      if(x.ge.sx.and.x.le.fx)then
c calculating the volume fraction of the liquid phase
      ffrac(i)=sdensity(i)*(sx-x)/
     .(fdensity(i)*(x-fx)+sdensity(i)*(sx-x))
c calculating the volume fraction of the solid phase
      sfrac(i)=1.-ffrac(i)
      end if
c check if the calculated value is out of the range
      if(x.gt.fx)then
      ffrac(i)=1.
      sfrac(i)=0.
      end if
      if(x.lt.sx)then
      ffrac(i)=0.
      sfrac(i)=1.
      end if
      end if
c accumulate the volume fraction indicator
      if(sfrac(i).eq.1.)nsum=nsum+1
10    continue
      if(nsum.eq.nnode)nvid='all solid'
      if(nsum.eq.0)nvid='all fluid'
      if(nsum.gt.0.and.nsum.lt.nnode)nvid='mixed'
      print*,nvid
      return
      end
c
c
c calculating phase transformation from temperature
      subroutine cctdiag
      implicit double precision (a-h,o-z)
      parameter(nmax=225,nemax=196,nbmax=60)
      character*20 area
      common/geometry/nnode,nelem,time,dtime,beta,nbc,nbcq,nbct,ierr
      common/vol_/sfrac(nmax),ffrac(nmax),sdensity(nmax),fdensity(nmax)
      common/temperature/theta(nmax),gtheta(nmax),ptheta(nmax),
     .          dtheta(nmax),ptk3(nmax),tk3(nmax)
      common/phs_/strnph(nmax),pstrnph(nmax),dstrnph(nmax),dvf(nmax),
     .          va(nmax),vb(nmax),vf(nmax),vp(nmax),vm(nmax),tmax(nmax)
      common/cool/crate,theta0,thetaf,timef
      common/chk_/area
c va : austensite volume fraction
c vb : bainite volume fraction
c vf : fearlite volume fraction
c vp : pearlite volume fraction
c vm : martensite volume fraction
      theta0=870.
      do 10 i=1,nnode
      dvf(i)=0.
      strnph(i)=0.
      thetaf=theta(i)-273.
      pthetaf=ptheta(i)-273.
      tmax(i)=dmax1(tmax(i),theta(i))
      if(sfrac(i).lt.1.)then
      va(i)=0.
      vb(i)=0.
      vf(i)=0.
      vp(i)=0.
      vb(i)=0.
      vm(i)=0.
      pstrnph(i)=0.
      dstrnph(i)=0.
      go to 10
      end if
c finding the max temperature to ensure it up to theta0 (800)
c if volume fraction less than 1.e-05
c if max temperature not exceeds 800 C
c no cct diagram
c   if(thetaf.le.0.or.sfrac(i).le.1.e-05.or.
c   .  tmax(i)-273..le.theta0)then
      if(tmax(i)-273..le.theta0)then
      va(i)=0.
      vb(i)=0.
      vf(i)=0.
      vp(i)=1.
      vm(i)=0.
      pstrnph(i)=0.
      dstrnph(i)=0.
      go to 10
      end if
c_______________________________________________________________
c above 800 and has solid then all austensite
c heating but not totally melt
      if(thetaf.ge.theta0)then
      va(i)=1.
      vf(i)=0.
      vp(i)=0.
      vb(i)=0.
      vm(i)=0.
      go to 10
      end if
c*******************************************************************
c real cct
c*******************************************************************
c if cooling occurs all after 800 c, standard procedure
      if(dtheta(i).lt.0..and.pthetaf.le.theta0.and.
     .thetaf.lt.theta0.and.tmax(i)-273.ge.theta0)then
      if(va(i).le.1.e-02)go to 10
c determine the cooling time
      crate=dtheta(i)/dtime
c determine the equilibrium cooling time
      timef=(thetaf-theta0)/crate
      call phase(thetaf,cva,cvf,cvp,cvb,cvm)
c determinte the shifted volumein fraction
      timef=(pthetaf-theta0)/crate
      call phase(pthetaf,sva,svf,svp,svb,svm)
      if(sva.le.1.e-010)then
      dv=va(i)
      else
      dv=va(i)/sva
      end if
      ddf=cvf-svf
      ddp=cvp-svp
      ddb=cvb-svb
      ddm=cvm-svm
c increment of ferrite
      dvf(i)=    ddf*dv
      vf(i)=vf(i)+ddf*dv
      vp(i)=vp(i)+ddp*dv
      vb(i)=vb(i)+ddb*dv
      vm(i)=vm(i)+ddm*dv
c remaining Austenite
      va(i)=1.-(vf(i)+vp(i)+vb(i)+vm(i))
      end if
c*******************************************************************
10    continue
      return
      end
c
c
      subroutine phase(theta,va,vf,vp,vb,vm)
      implicit double precision (a-h,o-z)
      external xbar,ccurve,a100,a90,a50,a10,a00,bm
      common/cool/crate,theta0,thetaf,timef
      common/vcoef/power(2)
      character*20 area,rstatus
c initialize all volume fraction before determined
      va=0.
      vf=0.
      vp=0.
      vb=0.
      vm=0.
c*****************************************************
      x=xbar(timef,thetaf/theta0)
c ************finding the primary roots of a100,a90,a50,a10,a00
c finding the intersection for a100
      xi=log(0.1)
      xf=log(2000.)
      call troot(a100,ccurve,xi,xf,a100x,rstatus)
c finding the intection for a90
      xi=log(0.1)
      xf=log(2000.)
      call troot(a90,ccurve,xi,xf,a90x,rstatus)
c finding the intection for a50
      xi=log(0.1)
      xf=log(2000.)
      call troot(a50,ccurve,xi,xf,a50x,rstatus)
c finding the intection for a10
      xi=log(0.1)
      xf=log(2000.)
      call troot(a10,ccurve,xi,xf,a10x,rstatus)
c finding the intection for a00
      xi=log(0.1)
      xf=log(2000.)
      call troot(a00,ccurve,xi,xf,a00x,rstatus)
c finding the volume fraction for aus vx
      a100y=a100(a100x)
      a90y=a90(a90x)
      a50y=a50(a50x)
      a10y=a10(a10x)
      a00y=a00(a00x)
c finding the volume fraction been transformed
      call findvx(a100x,a90x,a50x,a10x,a00x,
     .         a100y,a90y,a50y,a10y,a00y,x,vx,theta)
c vx represents the volume fraction Austensite been transformed
c initialize all volume fraction
      va=0.
      vf=0.
      vp=0.
      vb=0.
      vm=0.
c checking the locating area
c*****************************************************
c full Austensite area (a area)
c*****************************************************
      if(a100(x).lt.theta)then
      area='a area'
      va=1.
      go to 100
      end if
c*****************************************************
c pure Ferrite area checking
c*****************************************************
      if(a100(x).gt.theta.and.fp(x).lt.theta.
     .and.bfp(x).lt.theta)then
      area='f area'
      va=1.-vx
      vf=vx
      go to 100
      end if
c*****************************************************
c pure Pearlite area checking
c*****************************************************
      if(fp(x).gt.theta.and.a00(x).lt.theta.and.
     .  bfp(x).lt.theta)then
      area='p area'
c finding interection between curve and fp
      xi=log(0.7)
      xf=log(2000.)
      call troot(fp,ccurve,xi,xf,xfp,rstatus)
      thetafp=fp(xfp)
c xbar and theta on the intersection saturation value of fearlite
      ttime=(thetafp-theta0)/crate
c saturation volume fraction of fearlite
      va=1.-vx
      vf=1.-exp(-thetafp**power(1)*ttime**power(2))
      vp=vx-vf
      go to 100
      end if
c*****************************************************
c Bainite area checking
c*****************************************************
      if(a100(x).gt.theta.and.bfp(x).gt.theta.and.
     .   bm(x).lt.theta.and.a00(x).lt.theta)then
      area='b area'
c finding interection between curve and fp
      xi=log(0.7)
      xf=log(2000.)
      call troot(fp,ccurve,xi,xf,xfp,rstatus)
      if(rstatus.eq.'no root')then
      vfp=0.
      else
      thetafp=fp(xfp)
      ttime=(thetafp-theta0)/crate
c the volume fraction at the intersection of fp curve
      vfp=1.-exp(-thetafp**power(1)*ttime**power(2))
      end if
c finding intersection between curve and bfp
      xi=log(0.23)
      xf=log(6.)
      call troot(bfp,ccurve,xi,xf,xbfp,rstatus)
      if(rstatus.eq.'no root')then
      vbfp=0.
      else
      thetafp=bfp(xbfp)
      ttime=(thetafp-theta0)/crate
      vbfp=1.-exp(-thetafp**power(1)*ttime**power(2))
      end if
c if no interection between fp and curve,
      if(xfp.eq.0.)then
      va=1.-vx
      vf=vbfp
      vb=vx-vbfp
      go to 100
      end if
c if no intersection between bfp and curve,(should also no intection
c between fp and curve)
      if(xbfp.eq.0.)then
      va=1.-vx
      vb=vx
      go to 100
      end if
c if both has intersection ,
      if(xfp.gt.0.and.xbfp.gt.0.)then
      va=1.-vx
      vf=vfp
      vp=vbfp-vfp
      vb=vx-vbfp
      go to 100
      end if
      end if
c*****************************************************
c Martensite area checking
c*****************************************************
      if(bm(x).gt.theta.and.a00(x).lt.theta)then
      area='m area'
c finding interection between curve and fp
      xi=log(0.7)
      xf=log(2000.)
      call troot(fp,ccurve,xi,xf,xfp,rstatus)
      if(rstatus.eq.'no root')then
      vfp=0.
      else
      thetafp=fp(xfp)
      ttime=(thetafp-theta0)/crate
      vfp=1.-exp(-thetafp**power(1)*ttime**power(2))
      end if
c finding interection between curve and bfp
      xi=log(0.23)
      xf=log(6.)
      call troot(bfp,ccurve,xi,xf,xbfp,rstatus)
      if(rstatus.eq.'no root')then
      vbfp=0.
      else
      thetafp=bfp(xbfp)
      ttime=(thetafp-theta0)/crate
      vbfp=1.-exp(-thetafp**power(1)*ttime**power(2))
      end if
c finding intersection between curve and bm
      xi=log(0.1)
      xf=log(1.7)
      call troot(bm,ccurve,xi,xf,xbm,rstatus)
c vbm must have root
      thetafp=bm(xbm)
      ttime=(thetafp-theta0)/crate
      vbm=1.-exp(-thetafp**power(1)*ttime**power(2))
c if no intersection between fp and curve
      if(xfp.eq.0.)then
      va=1.-vx
      vf=vbfp
      vb=vbm-vbfp
      vm=vx-vbm
      go to 100
      end if
c if no intersection between bfp and curve,(should also no intection
c between fp and curve)
      if(xbfp.eq.0.)then
      va=1.-vx
      vb=vbm
      vm=vx-vbm
      go to 100
      end if
c if both has intersection ,
      if(xfp.gt.0.and.xbfp.gt.0.)then
      va=1.-vx
      vf=vfp
      vp=vbfp-vfp
      vb=vbm-vbfp
      vm=vx-vbm
      go to 100
      end if
      end if
c*****************************************************
c After transformation area checking
c*****************************************************
c in 6 area, remain the same
      if(a00(x).gt.theta)then
      area='no a area'
c check if has fp root
      xi=log(0.7)
      xf=log(2000.)
      call troot(fp,ccurve,xi,xf,xfp,rstatus)
c if no root then is on the left side 1 and 2 intersections
      if(rstatus.eq.'no root')then
c check if on the 2 intersection area
      xi=log(0.23)
      xf=log(6.)
      call troot(bfp,ccurve,xi,xf,xbfp,rstatus)
c if no root on bfp then only in 1 section area
      if(rstatus.eq.'no root')then
      xi=log(0.1)
      xf=log(1.7)
      call troot(bm,ccurve,xi,xf,xbm,rstatus)
      thetafp=bm(xbm)
      ttime=(thetafp-theta0)/crate
      vbm=1.-exp(-thetafp**power(1)*ttime**power(2))
      va=0.
      vf=0.
      vp=0.
      vb=vbm
      vm=1.-vbm
      go to 100
      else
c if has root on bfp then on 2 section
c finding value for bfp
      thetafp=bfp(xbfp)
      ttime=(thetafp-theta0)/crate
      vbfp=1.-exp(-thetafp**power(1)*ttime**power(2))
c finding value for bm
      xi=log(0.1)
      xf=log(1.7)
      call troot(bm,ccurve,xi,xf,xbm,rstatus)
      thetafp=bm(xbm)
      ttime=(thetafp-theta0)/crate
      vbm=1.-exp(-thetafp**power(1)*ttime**power(2))
      vf=vbfp
      vb=vbm-vbfp
      vm=1.-vbm
      go to 100
      end if
c *****************************************************
c if fp has root
c *****************************************************
      else
c check if bfp has root
      xi=log(0.23)
      xf=log(6.)
      call troot(bfp,ccurve,xi,xf,xbfp,rstatus)
c if bfp has no root then on the right side of 1 section
      if(rstatus.eq.'no root')then
      thetafp=fp(xfp)
      ttime=(thetafp-theta0)/crate
      va=0.
      vf=1.-exp(-thetafp**power(1)*ttime**power(2))
      vp=1.-vf
      vb=0.
      vm=0.
      go to 100
      else
c if fp has root check if bm has root
      xi=log(0.1)
      xf=log(1.7)
      call troot(bm,ccurve,xi,xf,xbm,rstatus)
c if bm has not root then in the middle of 2 section area
      if(rstatus.eq.'no root')then
c finding value of fp
      thetafp=fp(xfp)
      ttime=(thetafp-theta0)/crate
      vfp=1.-exp(-thetafp**power(1)*ttime**power(2))
c finding value of bfp
      thetafp=bfp(xbfp)
      ttime=(thetafp-theta0)/crate
      vbfp=1.-exp(-thetafp**power(1)*ttime**power(2))
      va=0.
      vf=vfp
      vp=vbfp-vfp
      vb=1.-vbfp
      vm=0.
      go to 100
      else
c if bm has root then in the 3 section area
c finding valuve of fp
      thetafp=fp(xfp)
      ttime=(thetafp-theta0)/crate
      vfp=1.-exp(-thetafp**power(1)*ttime**power(2))
c finding value of bfp
      thetafp=bfp(xbfp)
      ttime=(thetafp-theta0)/crate
      vbfp=1.-exp(-thetafp**power(1)*ttime**power(2))
c finding value of bm
      call troot(bm,ccurve,xi,xf,xbm,rstatus)
      thetafp=bm(xbm)
      ttime=(thetafp-theta0)/crate
      vbm=1.-exp(-thetafp**power(1)*ttime**power(2))
      va=0.
      vf=vfp
      vp=vbfp-vfp
      vb=vbm-vbfp
      vm=1.-vbm
      go to 100
      end if
      end if
      end if
      end if
100   return
      end
c
c
c
c This program is to generate the CCT diagram on page 107
c 2/28/90 by Albert Sheng
      subroutine cctcurve
      implicit double precision (a-h,o-z)
      open(8,file='x')
      open(9,file='a100.y')
      open(10,file='a90.y')
      open(11,file='a50.y')
      open(12,file='a10.y')
      open(13,file='a00.y')
      open(14,file='bm.x')
      open(15,file='bm.y')
      open(16,file='bfp.x')
      open(17,file='bfp.y')
      open(18,file='fp.x')
      open(19,file='fp.y')
c
      do 10 x=log(0.1),log(2000.),(log(2000.)-log(0.1))/200.
c output a100 curve
      write(8,*)x
      write(9,*)a100(x)
      write(10,*)a90(x)
      write(11,*)a50(x)
      write(12,*)a10(x)
      write(13,*)a00(x)
c plot bm curve
      if(x.le.log(1.7))then
      write(14,*)x
      write(15,*)bm(x)
      end if
c plot bfp curve
      if(x.ge.log(0.23).and.x.le.log(6.))then
      write(16,*)x
      write(17,*)bfp(x)
      end if
c plot fp curve
      if(x.ge.log(0.7).and.x.le.log(2000.))then
      write(18,*)x
      write(19,*)fp(x)
      end if
10    continue
      return
      end
c
c
      function xbar(time,theta)
c xbar function transfer time domain into log(bardiameter) domain
      implicit double precision (a-h,o-z)
      data c0,c1,e0,e1,e2/2.20626887318564,1.23812868667821,
     .6.88511125225169,9.362976704534345E-003,0.211150819432928/
      aa=log(0.1e0)
      bb=log(2500.e0)
      thetap=(2.*theta-1.1)/0.7
      b0=c0+c1*thetap
      b1=e0+e1*thetap+e2*(2.*thetap**2-1.)
      xbar=0.5*((log(time)-b0)*(bb-aa)/b1+aa+bb)
      return
      end
c
c
c a100_x and a100_y 100% austenite
c when x=0 austenite >0
      function a100(x)
      implicit double precision (a-h,o-z)
      dimension b(7)
      data b/695.765781907970,
     .      133.958278976231 ,
     .      -77.7480995152071,
     .      45.2662046740160,
     .      -23.8196967436091,
     .      11.9087474261754,
     .      -6.44806908880682/
      aa=log(0.1)
      bb=log(2000.)
c change the range from [a,b] to [-1,1]
      z=(2.*x-aa-bb)/(bb-aa)
      a100=0.
      do 30 i=1,7
      a100=a100+b(i)*cheb(i-1,z)
30    continue
      return
      end
c
c a90_x and a90_y 90% austenite
c when x=0 austenite >0
      function a90(x)
      implicit double precision (a-h,o-z)
      dimension b(5)
      data b/650.683978264756,
     .      156.670409819559,
     .      -84.6470852735050,
     .      30.3973081512585,
     .      4.89810687958947/
      aa=log(0.1)
      bb=log(2000.)
c change the range from [a,b] to [-1,1]
      z=(2.*x-aa-bb)/(bb-aa)
      a90=0.
      do 30 i=1,5
      a90=a90+b(i)*cheb(i-1,z)
30    continue
      return
      end
c
c
c a50_x and a50_y 50% austenite
c when x=0 austenite >0
      function a50(x)
      implicit double precision (a-h,o-z)
      dimension b(5)
      data b/606.032115323779,
     .      172.777130033864,
     .      -91.5632640627293,
     .      26.1981949620063,
     .      0.948907420028569/
      aa=log(0.1)
      bb=log(2000.)
c change the range from [a,b] to [-1,1]
      z=(2.*x-aa-bb)/(bb-aa)
      a50=0.
      do 30 i=1,5
      a50=a50+b(i)*cheb(i-1,z)
30    continue
      return
      end
c
c a10_x and a10_y 10% austenite
c when x=0 austenite >0
      function a10(x)
      implicit double precision (a-h,o-z)
      dimension b(7)
      data b/531.156389047532,
     .      196.548358737901,
     .      -80.6353477280484,
     .      2.44779837281945,
     .      26.2913413670471,
     .      -23.9521856933793,
     .      6.71633055313402/
      aa=log(0.1)
      bb=log(2000.)
c change the range from [a,b] to [-1,1]
      z=(2.*x-aa-bb)/(bb-aa)
      a10=0.
      do 30 i=1,7
      a10=a10+b(i)*cheb(i-1,z)
30    continue
      return
      end
c
c
c a00_x and a00_y 00% austenite
c when x=0 austenite >0
      function a00(x)
      implicit double precision (a-h,o-z)
      dimension b(19)
      data b/472.141347250132,243.520380356513,-79.6737084675743,
     .-23.2041286035158,44.0300232082725,-11.8753451139910,
     .-16.9408757302420,14.9793534946935,-0.169506114918057,
     .-9.81216287635566,6.21927132676693,2.91903857473304,
     .-5.38626535612094,1.82154078716601,3.66660800892100,
     .-2.84846490316363,-0.293821930465738,2.23664261944657,
     .-1.32398968433389/
      aa=log(0.1)
      bb=log(2000.)
c change the range from [a,b] to [-1,1]
      z=(2.*x-aa-bb)/(bb-aa)
      a00=0.
      do 30 i=1,19
      a00=a00+b(i)*cheb(i-1,z)
30    continue
      return
      end
c
c
c
c mb_x and mb_y martensite and bainite
c when x=0 mb >0
      function bm(x)
      implicit double precision (a-h,o-z)
      dimension b(3)
      data b/389.395580261642,
     .      -15.3883470388454,
     .      -4.46104154972445/
      aa=log(0.1)
      bb=log(1.7)
c change the range from [a,b] to [-1,1]
      z=(2.*x-aa-bb)/(bb-aa)
      bm=0.
      do 30 i=1,3
      bm=bm+b(i)*cheb(i-1,z)
30    continue
      return
      end
c
c bfp_x and bfp_y bainite, pearlite and fearlite
c when x=0 bfp >0
      function bfp(x)
      implicit double precision (a-h,o-z)
      dimension b(3)
      data b/586.345677043283,
     .      -14.4135643311956,
     .      -0.442915455170996/
      aa=log(0.23)
      bb=log(6.)
c change the range from [a,b] to [-1,1]
      z=(2.*x-aa-bb)/(bb-aa)
      bfp=0.
      do 30 i=1,3
      bfp=bfp+b(i)*cheb(i-1,z)
30    continue
      return
      end
c
c
c fp_x and bf_y fearlite and pearlite
c when x=0 fp >0
      function fp(x)
      implicit double precision (a-h,o-z)
      dimension b(4)
      data b/653.107184719490,
     .      42.4351023833193,
     .      -12.3380263995331,
     .      2.61277979437840/
      aa=log(0.7)
      bb=log(2000.)
c change the range from [a,b] to [-1,1]
      z=(2.*x-aa-bb)/(bb-aa)
      fp=0.
      do 30 i=1,4
      fp=fp+b(i)*cheb(i-1,z)
30    continue
      return
      end
c
c
c
c
c c chebychev polynomial
      function cheb(n,x)
      implicit double precision (a-h,o-z)
      cheb0=1.
      cheb1=x
      if(n.eq.0)cheb=cheb0
      if(n.eq.1)cheb=cheb1
      if(n.ge.2)then
      nterm=1
10    nterm=nterm+1
      cheb=2.*x*cheb1-cheb0
      cheb0=cheb1
      cheb1=cheb
      if(nterm.lt.n)go to 10
      end if
      return
      end
c
c
      subroutine troot(f1,f2,xi,xfi,rootx,rstatus)
      implicit double precision (a-h,o-z)
      dimension xroot(5)
      character*20 rstatus
      data eps/1.e-4/
      f(x)=f1(x)-f2(x)
      iroot=0
      xf=xi+0.1
      a=f(xi)
93    b=f(xf)
      k=0
      s=xf
      t=b
      if(a*b)2,2,4
2     u=xf-b*(xf-xi)/(b-a)
      k=k+1
      if(abs(u-xf)-eps)5,5,6
6     xi=xf
      a=b
      xf=u
      b=f(u)
      if(k-200)2,2,4
5     xroot(iroot+1)=u
      iroot=iroot+1
4     a=t
      xi=s
      xf=s+0.1
      if(xf-xfi)93,30,30
30    if(iroot.ge.1)then
      rootx=xroot(1)
      rstatus='has root'
      end if
      if(iroot.eq.0)then
      rootx=0.
      rstatus='no root'
      end if
      return
      end
c cooling curve for current position
c this x represents logx=x' already
c xbar function transfer time domain into log(bardiameter) domai\n
      function ccurve(x)
      implicit double precision (a-h,o-z)
      common/cool/crate,theta0,thetaf,timef
      data c0,c1,e0,e1,e2/2.20626887318564,1.23812868667821,
     .6.88511125225169,9.362976704534345E-003,0.211150819432928/
c normalize the theta
      thetan=thetaf/theta0
      aa=log(0.1e0)
      bb=log(2500.e0)
      thetap=(2.*thetan-1.1)/0.7
      b0=c0+c1*thetap
      b1=e0+e1*thetap+e2*(2.*thetap**2-1.)
      ccurve=crate*exp(b0+b1*(2.*x-aa-bb)/(bb-aa))+theta0
      return
      end
c
c
c finding the volume fraction vx, vx represents the amout of
c austensite beeing transform
c x1,x2,x3,x4,x5 are xbar
c y1,y2,y3,y4,y4 are theta
      subroutine findvx(x1,x2,x3,x4,x5,
     .             y1,y2,y3,y4,y5,x0,vx,theta)
      implicit double precision (a-h,o-z)
      dimension a(2,2),f(2),x(5),y(5),c(5)
      common/cool/crate,theta0,thetaf,timef
      common/vcoef/power(2)
      data c0,c1,e0,e1,e2/2.20626887318564,1.23812868667821,
     .6.88511125225169,9.362976704534345E-003,0.211150819432928/
c min at beginning vx=0.01 log(-log(1-vx)) vx=0.01--->0.99
      data c/-4.6,-2.25,-0.36651,0.834,1.527/
c 10e-5
c     data a,b,c/-11.5,-0.3665,2.4434/
c normalize the theta
      thetan=thetaf/theta0
      vx=0.
      aa=log(0.1)
      bb=log(2500.)
      thetap=(2.*thetan-1.1)/0.7
      b0=c0+c1*thetap
      b1=e0+e1*thetap+e2*(2.*thetap**2-1.)
      x(1)=x1
      x(2)=x2
      x(3)=x3
      x(4)=x4
      x(5)=x5
      y(1)=y1
      y(2)=y2
      y(3)=y3
      y(4)=y4
      y(5)=y5
      a(1,1)=0.
      a(1,2)=0.
      a(2,1)=0.
      a(2,2)=0.
      f(1)=0.
      f(2)=0.
      power(1)=0.
      power(2)=0.
c change the domain from xbar to log(cooling time)
      do 10 i=1,5
      clog=(b0+b1*(2.*x(i)-aa-bb)/(bb-aa))
      a(1,1)=a(1,1)+log(y(i))*log(y(i))
      a(1,2)=a(1,2)+log(y(i))*clog
      a(2,2)=a(2,2)+clog*clog
      f(1)=f(1)+log(y(i))*c(i)
      f(2)=f(2)+clog*c(i)
10    continue
      a(2,1)=a(1,2)
      call dlslsf(2,a,2,f,power)
c     print*,'power=',power(1),power(2)
c if thetaf is outside the area no transformation occurs
      if(a00(x0).gt.theta)then
      vx=1.
      go to 20
      end if
c using the Avrami equation
      ttime=(theta-theta0)/crate
      if(abs(thetaf**power(1)*ttime**power(2)).gt.1.e05)then
      vx=1.
      else
      vx=1.-exp(-theta**power(1)*ttime**power(2))
      end if
20    return
      end
c
c
c
      subroutine treform
      implicit double precision (a-h,o-z)
      parameter(nmax=225,nemax=196,nbmax=60)
      common/geometry/nnode,nelem,time,dtime,beta,nbc,nbcq,nbct,ierr
      common/temperature/theta(nmax),gtheta(nmax),ptheta(nmax),
     .             dtheta(nmax),ptk3(nmax),tk3(nmax)
      common/shp_/xcod(nmax),ycod(nmax),iel(nemax,4)
      common/phs_/strnph(nmax),pstrnph(nmax),dstrnph(nmax),dvf(nmax),
     .         va(nmax),vb(nmax),vf(nmax),vp(nmax),vm(nmax),tmax(nmax)
      theta0=870.
      do 10 i=1,nnode
c determine the current total phase strain
      strnph(i)=(vb(i)*0.033+vm(i)*0.044)/3.
c     strnph(i)=vm(i)*0.044/3.
c   delterme the increment phase strain
      dstrnph(i)=strnph(i)-pstrnph(i)
c replace the previous phase strain for the next time increment
      pstrnph(i)=strnph(i)
c calculating the temperature increment
      dtheta(i)=theta(i)-ptheta(i)
c restore the previous value
      ptheta(i)=theta(i)
      ptk3(i)=tk3(i)
10    continue
      return
      end
c
c
c
      subroutine toutput
      implicit double precision (a-h,o-z)
      parameter(nmax=225,nemax=196,nbmax=60)
      character*50 id,tpath,eppath,cctpath,coupath,pcase,matpath,nrun,
     .         nvid,pnvid,cname,epcase
      common/path/id,tpath,eppath,cctpath,coupath,pcase,matpath,nrun,
     .         nvid,pnvid,cname,epcase
      common/geometry/nnode,nelem,time,dtime,beta,nbc,nbcq,nbct,ierr
      common/shp_/xcod(nmax),ycod(nmax),iel(nemax,4)
      common/vol_/sfrac(nmax),ffrac(nmax),sdensity(nmax),fdensity(nmax)
      common/growth/psfrac(nmax),growth(nemax,2)
      common/temperature/theta(nmax),gtheta(nmax),ptheta(nmax),
     .             dtheta(nmax),ptk3(nmax),tk3(nmax)
      common/phs_/strnph(nmax),pstrnph(nmax),dstrnph(nmax),dvf(nmax),
     .         va(nmax),vb(nmax),vf(nmax),vp(nmax),vm(nmax),tmax(nmax)
      write(8,*)'the current time is ',time
      if(id.eq.'mixed'.or.cctpath.eq.'phase')
     .   write(9,*)'the current time is ',time
c    write(8,*)'node  temperature (K)   d temperature (K)'
      if(id.eq.'mixed'.and.cctpath.eq.'no phase')
     .   write(9,*)'node    volume fracion of solid'
      if(cctpath.eq.'phase')
     .   write(9,*)'
     .node, fraction, austensite, pearlite, ferrite,bainite, martensite, phase strain'
      do 10 i=1,nnode
      if(tpath.ne.'no theta')write(8,101)i,theta(i)
c    if(tpath.ne.'no theta')write(8,*)theta(i)
      if(id.eq.'mixed'.and.cctpath.eq.'no phase')write(9,101)i,sfrac(i)
      if(cctpath.eq.'phase')
     . write(9,707)i,sfrac(i),va(i),vp(i),vf(i),vb(i),vm(i),dstrnph(i)
10    continue
c determine the crystal growth
      if(nvid.eq.'mixed'.and.pnvid.eq.'mixed')then
      write(14,*)'the current time is ',time
      write(14,*)'node  x growth direction      y growth direction'
      do 20 ne=1,nelem
      ip1=iel(ne,1)
      ip2=iel(ne,2)
      ip3=iel(ne,3)
      ip4=iel(ne,4)
      cvolume=( sfrac(ip1)+ sfrac(ip2)+ sfrac(ip3)+ sfrac(ip4))*0.25
      pvolume=(psfrac(ip1)+psfrac(ip2)+psfrac(ip3)+psfrac(ip4))*0.25
c only when if solidified,
      if(cvolume.gt.pvolume)then
      call grow(xcod(ip1),ycod(ip1),xcod(ip2),ycod(ip2),
     .         xcod(ip3),ycod(ip3),xcod(ip4),ycod(ip4),
     .         theta(ip1),theta(ip2),theta(ip3),theta(ip4),
     .         growth(ne,1),growth(ne,2))
      end if
      write(14,202)ne,growth(ne,1),growth(ne,2)
20    continue
      end if
101   format(i3,1(',',e10.4))
c 101  format(i3,2(',',e10.4))
707   format(i3,7(',',e10.4))
202   format(i3,2(',',e10.4))
      return
      end
c
c
      subroutine grow(x1,y1,x2,y2,x3,y3,x4,y4,th1,th2,th3,th4,
     .             growthx,growthy)
      implicit double precision (a-h,o-z)
      dimension x(4),y(4),xi(0:2),eta(0:2),shapn(4),vjn(2,2),derin(2,4)
      data xi   / 0.,-0.57735026,0.57735026/
      data eta  / 0.,-0.57735026,0.57735026/
c store the coordinate in the local array
      x(1)=x1
      y(1)=y1
      x(2)=x2
      y(2)=y2
      x(3)=x3
      y(3)=y3
      x(4)=x4
      y(4)=y4
      growthx=0.
      growthy=0.
      dvolume=0.
      do 30 ixi=1,2
      do 40 ieta=1,2
c define the shape function in an usual way
      shapn(1)=(1.-xi(ixi))*(1.-eta(ieta))/4.
      shapn(2)=(1.+xi(ixi))*(1.-eta(ieta))/4.
      shapn(3)=(1.+xi(ixi))*(1.+eta(ieta))/4.
      shapn(4)=(1.-xi(ixi))*(1.+eta(ieta))/4.
c the derivatives using usual shape functions
      derin(1,1)=-(1.-eta(ieta))/4.
      derin(1,2)= (1.-eta(ieta))/4.
      derin(1,3)= (1.+eta(ieta))/4.
      derin(1,4)=-(1.+eta(ieta))/4.
c
      derin(2,1)=-(1.-xi(ixi))/4.
      derin(2,2)=-(1.+xi(ixi))/4.
      derin(2,3)= (1.+xi(ixi))/4.
      derin(2,4)= (1.-xi(ixi))/4.
c initilize the jacobian matrix
      do 50 i=1,2
      do 60 j=1,2
      vjn(i,j)=0.
60    continue
50    continue
c define jacobian components
      do 100 nn=1,4
c jacobian of usual shape functions
      vjn(1,1)=vjn(1,1)+derin(1,nn)*x(nn)
      vjn(1,2)=vjn(1,2)+derin(1,nn)*y(nn)
      vjn(2,1)=vjn(2,1)+derin(2,nn)*x(nn)
      vjn(2,2)=vjn(2,2)+derin(2,nn)*y(nn)
100   continue
c calculate the jacobian
      vjacon=vjn(1,1)*vjn(2,2)-vjn(1,2)*vjn(2,1)
      dn1x= (derin(1,1)*vjn(2,2)-derin(2,1)*vjn(1,2))/vjacon
      dn2x= (derin(1,2)*vjn(2,2)-derin(2,2)*vjn(1,2))/vjacon
      dn3x= (derin(1,3)*vjn(2,2)-derin(2,3)*vjn(1,2))/vjacon
      dn4x= (derin(1,4)*vjn(2,2)-derin(2,4)*vjn(1,2))/vjacon
      dn1y=(-derin(1,1)*vjn(2,1)+derin(2,1)*vjn(1,1))/vjacon
      dn2y=(-derin(1,2)*vjn(2,1)+derin(2,2)*vjn(1,1))/vjacon
      dn3y=(-derin(1,3)*vjn(2,1)+derin(2,3)*vjn(1,1))/vjacon
      dn4y=(-derin(1,4)*vjn(2,1)+derin(2,4)*vjn(1,1))/vjacon
c determine the normal unit vector of temperature
      growthx=growthx+(dn1x*th1+dn2x*th2+dn3x*th3+dn4x*th4)
      growthy=growthy+(dn1y*th1+dn2y*th2+dn3y*th3+dn4y*th4)
c volume
      dvolume=dvolume+vjacon
40    continue
30    continue
      rr=sqrt(growthx*growthx+growthy*growthy)
      growthx=growthx/rr
      growthy=growthy/rr
      return
      end
c
c
c
      subroutine forms
      implicit double precision (a-h,o-z)
      parameter(nmax=225,nemax=196,nbmax=60)
      character*40 sbc(2*nmax)
      common/matrix/sf1(2*nmax,2*nmax),sf3(2*nmax)
      common/geometry/nnode,nelem,time,dtime,beta,nbc,nbcq,nbct,ierr
      common/shp_/xcod(nmax),ycod(nmax),iel(nemax,4)
      common/temperature/theta(nmax),gtheta(nmax),ptheta(nmax),
     .             dtheta(nmax),ptk3(nmax),tk3(nmax)
      common/solid/su(2*nmax),du(2*nmax),psu(2*nmax)
      common/phs_/strnph(nmax),pstrnph(nmax),dstrnph(nmax),dvf(nmax),
     .         va(nmax),vb(nmax),vf(nmax),vp(nmax),vm(nmax),tmax(nmax)
      common/s_boundary/sbc,svalue(2*nmax)
      common/s_strain/dstrnxx(nemax,4),dstrnyy(nemax,4),
     .           dstrnxy(nemax,4),dstrnzz(nemax,4),
     .           dstrnexx(nemax,4),dstrneyy(nemax,4),
     .           dstrnexy(nemax,4),dstrnezz(nemax,4),
     .           dstrnpxx(nemax,4),dstrnpyy(nemax,4),
     .           dstrnpxy(nemax,4),dstrnpzz(nemax,4),pwork(nemax,4)
      common/tstrain/tstrnexx(nemax,4),tstrneyy(nemax,4),
     .           tstrnexy(nemax,4),tstrnezz(nemax,4),
     .           tstrnpxx(nemax,4),tstrnpyy(nemax,4),
     .           tstrnpxy(nemax,4),tstrnpzz(nemax,4),
     .           tstrnxx(nemax,4),tstrnyy(nemax,4),
     .           tstrnxy(nemax,4),
     .           p_zone(nemax,4)
      common/vol_/sfrac(nmax),ffrac(nmax),sdensity(nmax),fdensity(nmax)
      common/s_link/sk(8,8),skvp(8),skdi(8)
c initialize the matrix
      do 10 j=1,2*nnode
      do 20 i=1,2*nnode
      sf1(i,j)=0.
20    continue
      sf3(j)=0.
10    continue
c calculating the matrics components
      do 50 ne=1,nelem
      ip1=iel(ne,1)
      ip2=iel(ne,2)
      ip3=iel(ne,3)
      ip4=iel(ne,4)
c calculating the submatrics
c if the element is totally fluid, then only leave diagonal term be 1
      call sshape(xcod(ip1),ycod(ip1),xcod(ip2),ycod(ip2),
     .         xcod(ip3),ycod(ip3),xcod(ip4),ycod(ip4),
     .       theta(ip1),theta(ip2),theta(ip3),theta(ip4),
     .      dtheta(ip1),dtheta(ip2),dtheta(ip3),dtheta(ip4),
     .     pstrnph(ip1),pstrnph(ip2),pstrnph(ip3),pstrnph(ip4),
     .     tstrnpxx(ne,1),tstrnpyy(ne,1),tstrnpxy(ne,1),tstrnpzz(ne,1),
     .     tstrnpxx(ne,2),tstrnpyy(ne,2),tstrnpxy(ne,2),tstrnpzz(ne,2),
     .     tstrnpxx(ne,3),tstrnpyy(ne,3),tstrnpxy(ne,3),tstrnpzz(ne,3),
     .     tstrnpxx(ne,4),tstrnpyy(ne,4),tstrnpxy(ne,4),tstrnpzz(ne,4))
c accumulate the submatrics
      do 60 i=1,4
      ip=iel(ne,i)
      do 70 j=1,4
      jp=iel(ne,j)
      sf1(2*ip-1,2*jp-1)=sf1(2*ip-1,2*jp-1)+sk(2*i-1,2*j-1)
      sf1(2*ip-1,2*jp  )=sf1(2*ip-1,2*jp  )+sk(2*i-1,2*j  )
      sf1(2*ip  ,2*jp-1)=sf1(2*ip  ,2*jp-1)+sk(2*i  ,2*j-1)
      sf1(2*ip  ,2*jp  )=sf1(2*ip  ,2*jp  )+sk(2*i  ,2*j  )
70    continue
c accumulate the inelastic term
      sf3(2*ip-1)=sf3(2*ip-1)+skvp(2*i-1)+skdi(2*i-1)
      sf3(2*ip  )=sf3(2*ip  )+skvp(2*i  )+skdi(2*i  )
60    continue
50    continue
c add boundary condition and arrange the system equation
      do 100 i=1,nnode
c x displacement prescribed
      if(sbc(2*i-1).eq.'x solid displ prescribed')then
      do 120 j=1,2*nnode
      sf3(j)=sf3(j)-sf1(j,2*i-1)*svalue(2*i-1)
      sf1(2*i-1,j)=0.
      sf1(j,2*i-1)=0.
120   continue
      sf1(2*i-1,2*i-1)=1.
      sf3(2*i-1)=svalue(2*i-1)
      end if
c y displacement prescribed
      if(sbc(2*i).eq.'y solid displ prescribed')then
      do 130 j=1,2*nnode
      sf3(j)=sf3(j)-sf1(j,2*i  )*svalue(2*i  )
      sf1(2*i  ,j)=0.
      sf1(j,2*i  )=0.
130   continue
      sf1(2*i  ,2*i  )=1.
      sf3(2*i  )=svalue(2*i  )
      end if
c x force prescribed
      if(sbc(2*i-1).eq.'x solid force prescribed')
     .sf3(2*i-1)=sf3(2*i-1)+svalue(2*i-1)
c y force prescribed
      if(sbc(2*i  ).eq.'y solid force prescribed')
     .sf3(2*i  )=sf3(2*i  )+svalue(2*i  )
100   continue
      return
      end
c
c
      subroutine sshape(x1,y1,x2,y2,x3,y3,x4,y4,th1,th2,th3,th4,
     .           dtheta1,dtheta2,dtheta3,dtheta4,
     .           depsph1,depsph2,depsph3,depsph4,
     .     spxx1,spyy1,spxy1,spzz1,spxx2,spyy2,spxy2,spzz2,
     .     spxx3,spyy3,spxy3,spzz3,spxx4,spyy4,spxy4,spzz4)
      implicit double precision (a-h,o-z)
      dimension x(4),y(4),xi(0:2),eta(0:2),shapn(4),vjn(2,2),b(3,8),
     .         derin(2,4),dstrnp(3,4),pemode(3,3)
      character*50 id,tpath,eppath,cctpath,coupath,pcase,matpath,nrun,
     .         nvid,pnvid,cname,epcase
      common/path/id,tpath,eppath,cctpath,coupath,pcase,matpath,nrun,
     .         nvid,pnvid,cname,epcase
      common/sconst/emode(3,3),rmu,rlambda,e,poisson,bulk,expcof
      common/s_link/sk(8,8),skvp(8),skdi(8)
      data xi   / 0.,-0.57735026,0.57735026/
      data eta  / 0.,-0.57735026,0.57735026/
      expcof=1.17e-05
      do 10 j=1,8
      skvp(j)=0.
      skdi(j)=0.
      do 20 i=1,8
      sk(i,j)=0.
20    continue
      do 30 k=1,3
      b(k,j)=0.
30    continue
10    continue
c store the coordinate in the local array
      x(1)=x1
      y(1)=y1
      x(2)=x2
      y(2)=y2
      x(3)=x3
      y(3)=y3
      x(4)=x4
      y(4)=y4
c plane strain relation
      if(pcase.eq.'plane strain')then
c xx component
      dstrnp(1,1)=(spxx1+poisson*spzz1)
      dstrnp(1,2)=(spxx2+poisson*spzz2)
      dstrnp(1,3)=(spxx3+poisson*spzz3)
      dstrnp(1,4)=(spxx4+poisson*spzz4)
c yy component
      dstrnp(2,1)=(spyy1+poisson*spzz1)
      dstrnp(2,2)=(spyy2+poisson*spzz2)
      dstrnp(2,3)=(spyy3+poisson*spzz3)
      dstrnp(2,4)=(spyy4+poisson*spzz4)
c xy component
      dstrnp(3,1)=2.*spxy1
      dstrnp(3,2)=2.*spxy2
      dstrnp(3,3)=2.*spxy3
      dstrnp(3,4)=2.*spxy4
      end if
c plane stress relation
      if(pcase.eq.'plane stress')then
c xx component
      dstrnp(1,1)=spxx1
      dstrnp(1,2)=spxx2
      dstrnp(1,3)=spxx3
      dstrnp(1,4)=spxx4
c yy component
      dstrnp(2,1)=spyy1
      dstrnp(2,2)=spyy2
      dstrnp(2,3)=spyy3
      dstrnp(2,4)=spyy4
c xy component
      dstrnp(3,1)=2.*spxy1
      dstrnp(3,2)=2.*spxy2
      dstrnp(3,3)=2.*spxy3
      dstrnp(3,4)=2.*spxy4
      end if
c summing up gaussian integratin points
      do 60 ixi=1,2
      do 70 ieta=1,2
c define the order of the internal point
      if(ixi.eq.1.and.ieta.eq.1)kk=1
      if(ixi.eq.2.and.ieta.eq.1)kk=2
      if(ixi.eq.2.and.ieta.eq.2)kk=3
      if(ixi.eq.1.and.ieta.eq.2)kk=4
c define the shape function in an usual way
      shapn(1)=(1.-xi(ixi))*(1.-eta(ieta))/4.
      shapn(2)=(1.+xi(ixi))*(1.-eta(ieta))/4.
      shapn(3)=(1.+xi(ixi))*(1.+eta(ieta))/4.
      shapn(4)=(1.-xi(ixi))*(1.+eta(ieta))/4.
c interpolating the temperature according to the nodal temperature
      thetaint=th1*shapn(1)+th2*shapn(2)+
     .         th3*shapn(3)+th4*shapn(4)
c determine the dialational strain increment
      dtheta=(dtheta1*shapn(1)+dtheta2*shapn(2)+
     .         dtheta3*shapn(3)+dtheta4*shapn(4))
      dthstn=(thetaint-300.)*expcof
      depsph=depsph1*shapn(1)+depsph2*shapn(2)+
     .       depsph3*shapn(3)+depsph4*shapn(4)
c interpolating x and y
      xx=x(1)*shapn(1)+x(2)*shapn(2)+x(3)*shapn(3)+x(4)*shapn(4)
      yy=y(1)*shapn(1)+y(2)*shapn(2)+y(3)*shapn(3)+y(4)*shapn(4)
c modulus for solid
      call smodulus(thetaint-dtheta,xx,yy)
c replace the previous elastic constant
      pemode(1,1)=emode(1,1)
      pemode(1,2)=emode(1,2)
      pemode(1,3)=emode(1,3)
      pemode(2,1)=emode(2,1)
      pemode(2,2)=emode(2,2)
      pemode(2,3)=emode(2,3)
      pemode(3,1)=emode(3,1)
      pemode(3,2)=emode(3,2)
      pemode(3,3)=emode(3,3)
      call smodulus(thetaint,xx,yy)
      if(pcase.eq.'plane strain')then
c#####
      dthstn=dthstn*(1.+poisson)
c    dthstn=0.
c
      depsph=depsph*(1.+poisson)
c check for inhomogeneous problem
c    r=sqrt(xx*xx+yy*yy)
c    if(r.le.1.e-02)depsph=6.6e-03*(1.+poisson)
      end if
c the derivatives using usual shape functions  n
      derin(1,1)=-(1.-eta(ieta))/4.
      derin(1,2)= (1.-eta(ieta))/4.
      derin(1,3)= (1.+eta(ieta))/4.
      derin(1,4)=-(1.+eta(ieta))/4.
c
      derin(2,1)=-(1.-xi(ixi))/4.
      derin(2,2)=-(1.+xi(ixi))/4.
      derin(2,3)= (1.+xi(ixi))/4.
      derin(2,4)= (1.-xi(ixi))/4.
c initilize the jacobian matrix
      do 80 i=1,2
      do 90 j=1,2
      vjn(i,j)=0.
90    continue
80    continue
c define jacobian components
      do 100 nn=1,4
c jacobian of usual shape functions
      vjn(1,1)=vjn(1,1)+derin(1,nn)*x(nn)
      vjn(1,2)=vjn(1,2)+derin(1,nn)*y(nn)
      vjn(2,1)=vjn(2,1)+derin(2,nn)*x(nn)
      vjn(2,2)=vjn(2,2)+derin(2,nn)*y(nn)
100   continue
c calculate the jacobian
      vjacon=vjn(1,1)*vjn(2,2)-vjn(1,2)*vjn(2,1)
c upwind shape functions and usual shape function
      dn1x= (derin(1,1)*vjn(2,2)-derin(2,1)*vjn(1,2))/vjacon
      dn2x= (derin(1,2)*vjn(2,2)-derin(2,2)*vjn(1,2))/vjacon
      dn3x= (derin(1,3)*vjn(2,2)-derin(2,3)*vjn(1,2))/vjacon
      dn4x= (derin(1,4)*vjn(2,2)-derin(2,4)*vjn(1,2))/vjacon
      dn1y=(-derin(1,1)*vjn(2,1)+derin(2,1)*vjn(1,1))/vjacon
      dn2y=(-derin(1,2)*vjn(2,1)+derin(2,2)*vjn(1,1))/vjacon
      dn3y=(-derin(1,3)*vjn(2,1)+derin(2,3)*vjn(1,1))/vjacon
      dn4y=(-derin(1,4)*vjn(2,1)+derin(2,4)*vjn(1,1))/vjacon
c define the matrix b
      b(1,1)=dn1x
      b(1,3)=dn2x
      b(1,5)=dn3x
      b(1,7)=dn4x
c
      b(2,2)=dn1y
      b(2,4)=dn2y
      b(2,6)=dn3y
      b(2,8)=dn4y
c
      b(3,1)=dn1y
      b(3,2)=dn1x
      b(3,3)=dn2y
      b(3,4)=dn2x
      b(3,5)=dn3y
      b(3,6)=dn3x
      b(3,7)=dn4y
      b(3,8)=dn4x
c accumulate the submatrix
      do 200 i=1,8
      do 210 k=1,3
      do 220 l=1,3
      do 230 j=1,8
c formulate the submatrix associated with displacement increment
c 8 x 8
      sk(i,j)=sk(i,j)+b(k,i)*emode(k,l)*b(l,j)*vjacon
230   continue
c formulate the submatrix associated with viscoplastic strains
c 8 x 1
      skvp(i)=skvp(i)+b(k,i)*pemode(k,l)*dstrnp(l,kk)*vjacon
220   continue
210   continue
c formulate the submatrix associated with dilational inelastic strain
c 8 x 1 = (8 x 1 ) x (1 x 1)
      skdi(i)=skdi(i)+(b(1,i)+b(2,i))*
     .           (pemode(1,1)+pemode(1,2))*(dthstn+depsph)*vjacon
200   continue
70    continue
60    continue
      return
      end
c
c
c
      subroutine formf(niterate)
      implicit double precision (a-h,o-z)
      parameter(nmax=225,nemax=196,nbmax=60)
      character*40 fbc(2*nmax)
      character*4 bcq(nbmax)
      common/f_boundary/fbc,fvalue(2*nmax)
      common/matrix/sf1(2*nmax,2*nmax),sf3(2*nmax)
      common/geometry/nnode,nelem,time,dtime,beta,nbc,nbcq,nbct,ierr
      common/shp_/xcod(nmax),ycod(nmax),iel(nemax,4)
      common/vol_/sfrac(nmax),ffrac(nmax),sdensity(nmax),fdensity(nmax)
      common/temperature/theta(nmax),gtheta(nmax),ptheta(nmax),
     .            dtheta(nmax),ptk3(nmax),tk3(nmax)
      common/t_boundary/bcq,itbd(nbmax,2),valueq(nbmax,2),ielt(nbmax),
     .            valuet(nbmax)
      common/fluid/fv(2*nmax),cfk(2*nmax),pfk(2*nmax)
      common/solid/su(2*nmax),du(2*nmax),psu(2*nmax)
      common/f_link/svx(4),svy(4),fvx(4),fvy(4),fin1(8,8),fin2(8),
     .            fk(8,8),fk1(8,8),fk2(8,8),fk3(8),fk4(8),fsource(8)
      common/ftn_/ften(2)
c initialize the matrix
      do 10 j=1,2*nnode
      do 20 i=1,2*nnode
      sf1(i,j)=0.
20    continue
      sf3(j)=0.
c replace the previous value and initialize
      pfk(j)=cfk(j)
      cfk(j)=0.
10    continue
c calculating the matrics components
      do 50 ne=1,nelem
      ip1=iel(ne,1)
      ip2=iel(ne,2)
      ip3=iel(ne,3)
      ip4=iel(ne,4)
c raplce the global fluid velocity to local element
      fvx(1)=fv(2*ip1-1)
      fvy(1)=fv(2*ip1  )
      fvx(2)=fv(2*ip2-1)
      fvy(2)=fv(2*ip2  )
      fvx(3)=fv(2*ip3-1)
      fvy(3)=fv(2*ip3  )
      fvx(4)=fv(2*ip4-1)
      fvy(4)=fv(2*ip4  )
c determine the real incremental solid velocity
      svx(1)=du(2*ip1-1)/dtime
      svy(1)=du(2*ip1  )/dtime
      svx(2)=du(2*ip2-1)/dtime
      svy(2)=du(2*ip2  )/dtime
      svx(3)=du(2*ip3-1)/dtime
      svy(3)=du(2*ip3  )/dtime
      svx(4)=du(2*ip4-1)/dtime
      svy(4)=du(2*ip4  )/dtime
      call fshape(xcod(ip1),ycod(ip1),xcod(ip2),ycod(ip2),
     .            xcod(ip3),ycod(ip3),xcod(ip4),ycod(ip4),
     .           theta(ip1), theta(ip2), theta(ip3), theta(ip4),
     .          dtheta(ip1),dtheta(ip2),dtheta(ip3),dtheta(ip4),
     .  fdensity(ip1),fdensity(ip2),fdensity(ip3),fdensity(ip4),
     .  ffrac(ip1),ffrac(ip2),ffrac(ip3),ffrac(ip4))
c accumulate the submatrics
      do 60 i=1,4
      ip=iel(ne,i)
      do 70 j=1,4
      jp=iel(ne,j)
c the matrix associated with acceleration term
c the matrix associated with convective term and stiffness
      sf1(2*ip-1,2*jp-1)=sf1(2*ip-1,2*jp-1)+
     .      fk(2*i-1,2*j-1)*dtime
     .+(beta*fk1(2*i-1,2*j-1)+(1.-beta)*fk2(2*i-1,2*j-1))*dtime
     .    +fin1(2*i-1,2*j-1)
c
      sf1(2*ip-1,2*jp  )=sf1(2*ip-1,2*jp  )+
     .      fk(2*i-1,2*j  )*dtime
     .+(beta*fk1(2*i-1,2*j  )+(1.-beta)*fk2(2*i-1,2*j  ))*dtime
     .    +fin1(2*i-1,2*j  )
c
      sf1(2*ip  ,2*jp-1)=sf1(2*ip  ,2*jp-1)+
     .      fk(2*i  ,2*j-1)*dtime
     .+(beta*fk1(2*i  ,2*j-1)+(1.-beta)*fk2(2*i  ,2*j-1))*dtime
     .    +fin1(2*i  ,2*j-1)
c
      sf1(2*ip  ,2*jp  )=sf1(2*ip  ,2*jp  )+
     .      fk(2*i  ,2*j  )*dtime
     .+(beta*fk1(2*i  ,2*j  )+(1.-beta)*fk2(2*i  ,2*j  ))*dtime
     .    +fin1(2*i  ,2*j  )
c
c the matrix associated with convective term and stiffness
70    continue
c!RESTORED (B5): +theta_hat*SFORCE per (3.53)
      sf3(2*ip-1)=sf3(2*ip-1)
     .                  +fin2(2*i-1)
     .          -(1.-beta)*fk3(2*i-1)*dtime
     .          +beta*fk4(2*i-1)*dtime
      sf3(2*ip  )=sf3(2*ip  )
     .                  +fin2(2*i  )
     .          -(1.-beta)*fk3(2*i  )*dtime
     .          +beta*fk4(2*i  )*dtime
c body force term
      cfk(2*ip-1)=cfk(2*ip-1)+fsource(2*i-1)
      cfk(2*ip  )=cfk(2*ip  )+fsource(2*i  )
60    continue
50    continue
c adding the fluid surface tension term
      do 300 nb=1,nbcq
      if(bcq(nb).eq.'weld')then
      call ftension(xcod(itbd(nb,1)),ycod(itbd(nb,1)),
     .            xcod(itbd(nb,2)),ycod(itbd(nb,2)),
     .          theta(itbd(nb,1)),theta(itbd(nb,2)),
     .          ffrac(itbd(nb,1)),ffrac(itbd(nb,2)))
c only x component has such surface tension
c store the current boundary value
      cfk(2*itbd(nb,1)-1)=cfk(2*itbd(nb,1)-1)+ften(1)
      cfk(2*itbd(nb,2)-1)=cfk(2*itbd(nb,2)-1)+ften(2)
      end if
300   continue
c using general implicit method
      do 200 i=1,2*nnode
      sf3(i)=sf3(i)
     .+cfk(i)*dtime
     .+(beta*cfk(i)+(1.-beta)*pfk(i))*dtime
200   continue
c add boundary condition and arrange the system equation
      do 100 i=1,nnode
c x displacement prescribed
      if(fbc(2*i-1).eq.'x fluid velocity prescribed')then
      do 120 j=1,2*nnode
      sf3(j)=sf3(j)-sf1(j,2*i-1)*fvalue(2*i-1)*ffrac(i)
      sf1(2*i-1,j)=0.
      sf1(j,2*i-1)=0.
120   continue
      sf1(2*i-1,2*i-1)=1.
      sf3(2*i-1)=fvalue(2*i-1)*ffrac(i)
      end if
c y displacement prescribed
      if(fbc(2*i).eq.'y fluid velocity prescribed')then
      do 130 j=1,2*nnode
      sf3(j)=sf3(j)-sf1(j,2*i  )*fvalue(2*i  )*ffrac(i)
      sf1(2*i  ,j)=0.
      sf1(j,2*i  )=0.
130   continue
      sf1(2*i  ,2*i  )=1.
      sf3(2*i  )=fvalue(2*i  )*ffrac(i)
      end if
c x force prescribed
      if(fbc(2*i-1).eq.'x fluid force prescribed')
     .sf3(2*i-1)=sf3(2*i-1)+fvalue(2*i-1)*ffrac(i)
c y force prescribed
      if(fbc(2*i  ).eq.'y fluid force prescribed')
     .sf3(2*i  )=sf3(2*i  )+fvalue(2*i  )*ffrac(i)
100   continue
      return
      end
c
c
      subroutine fshape(x1,y1,x2,y2,x3,y3,x4,y4,th1,th2,th3,th4,
     .            dth1,dth2,dth3,dth4,
     .  fdensity1,fdensity2,fdensity3,fdensity4,
     .  f1,f2,f3,f4)
      implicit double precision (a-h,o-z)
      dimension x(4),y(4),xi(0:2),eta(0:2),shapn(4),vjn(2,2),b(3,8),
     .        derin(2,4),sn(2,8),fmat1(2,2),fmat2(2,8),fmat4(2),
     .        fstrain(3),fstress(3),theta(4),fden(4),ptheta(4),frac(4)
      common/f_link/svx(4),svy(4),fvx(4),fvy(4),fin1(8,8),fin2(8),
     .            fk(8,8),fk1(8,8),fk2(8,8),fk3(8),fk4(8),fsource(8)
      common/fconst/fmode(3,3),viscos,dlambda
      data xi   / 0.,-0.57735026,0.57735026/
      data eta  / 0.,-0.57735026,0.57735026/
      do 10 j=1,8
      do 20 i=1,8
      fk(i,j)=0.
      fk1(i,j)=0.
      fk2(i,j)=0.
      fin1(i,j)=0.
20    continue
      fin2(j)=0.
      fk3(j)=0.
      fk4(j)=0.
      fsource(j)=0.
      do 30 k=1,3
      b(k,j)=0.
30    continue
10    continue
c store the coordinate in the local array
      x(1)=x1
      y(1)=y1
      x(2)=x2
      y(2)=y2
      x(3)=x3
      y(3)=y3
      x(4)=x4
      y(4)=y4
      theta(1)=th1
      theta(2)=th2
      theta(3)=th3
      theta(4)=th4
      ptheta(1)=th1-dth1
      ptheta(2)=th2-dth2
      ptheta(3)=th3-dth3
      ptheta(4)=th4-dth4
      fden(1)=fdensity1
      fden(2)=fdensity2
      fden(3)=fdensity3
      fden(4)=fdensity4
      frac(1)=f1
      frac(2)=f2
      frac(3)=f3
      frac(4)=f4
c determine the pressure terms
      call pressure(x,y,ptheta)
c summing up gaussian integratin points
      do 60 ixi=1,2
      do 70 ieta=1,2
c define the order of the internal point
      if(ixi.eq.1.and.ieta.eq.1)kk=1
      if(ixi.eq.2.and.ieta.eq.1)kk=2
      if(ixi.eq.2.and.ieta.eq.2)kk=3
      if(ixi.eq.1.and.ieta.eq.2)kk=4
c define the shape function in an usual way
      shapn(1)=(1.-xi(ixi))*(1.-eta(ieta))/4.
      shapn(2)=(1.+xi(ixi))*(1.-eta(ieta))/4.
      shapn(3)=(1.+xi(ixi))*(1.+eta(ieta))/4.
      shapn(4)=(1.-xi(ixi))*(1.+eta(ieta))/4.
      thetaint=0.
      fdensity=0.
      fu=0.
      fv=0.
      su=0.
      sv=0.
      fraction=0.
      do 40 ie=1,4
c interpolating the temperature according to the nodal temperature
      thetaint=thetaint+theta(ie)*shapn(ie)
      fdensity=fdensity+fden(ie)*shapn(ie)
c volume fraction
      fraction=fraction+frac(ie)*shapn(ie)
c calculating fluid velocity
      fu=fu+fvx(ie)*shapn(ie)
      fv=fv+fvy(ie)*shapn(ie)
c calculating the solid velocity at integrating point
      su=su+svx(ie)*shapn(ie)
      sv=sv+svy(ie)*shapn(ie)
40    continue
c use partial solid velocity as a moving mesh
      su=(1.-fraction)*su
      sv=(1.-fraction)*sv
c the derivatives using usual shape functions  n
      derin(1,1)=-(1.-eta(ieta))/4.
      derin(1,2)= (1.-eta(ieta))/4.
      derin(1,3)= (1.+eta(ieta))/4.
      derin(1,4)=-(1.+eta(ieta))/4.
c
      derin(2,1)=-(1.-xi(ixi))/4.
      derin(2,2)=-(1.+xi(ixi))/4.
      derin(2,3)= (1.+xi(ixi))/4.
      derin(2,4)= (1.-xi(ixi))/4.
c initilize the jacobian matrix
      do 80 i=1,2
      do 90 j=1,2
      vjn(i,j)=0.
90    continue
80    continue
c define jacobian components
      do 100 nn=1,4
c jacobian of usual shape functions
      vjn(1,1)=vjn(1,1)+derin(1,nn)*x(nn)
      vjn(1,2)=vjn(1,2)+derin(1,nn)*y(nn)
      vjn(2,1)=vjn(2,1)+derin(2,nn)*x(nn)
      vjn(2,2)=vjn(2,2)+derin(2,nn)*y(nn)
100   continue
c calculate the jacobian
      vjacon=vjn(1,1)*vjn(2,2)-vjn(1,2)*vjn(2,1)
c upwind shape functions and usual shape function
      dn1x= (derin(1,1)*vjn(2,2)-derin(2,1)*vjn(1,2))/vjacon
      dn2x= (derin(1,2)*vjn(2,2)-derin(2,2)*vjn(1,2))/vjacon
      dn3x= (derin(1,3)*vjn(2,2)-derin(2,3)*vjn(1,2))/vjacon
      dn4x= (derin(1,4)*vjn(2,2)-derin(2,4)*vjn(1,2))/vjacon
      dn1y=(-derin(1,1)*vjn(2,1)+derin(2,1)*vjn(1,1))/vjacon
      dn2y=(-derin(1,2)*vjn(2,1)+derin(2,2)*vjn(1,1))/vjacon
      dn3y=(-derin(1,3)*vjn(2,1)+derin(2,3)*vjn(1,1))/vjacon
      dn4y=(-derin(1,4)*vjn(2,1)+derin(2,4)*vjn(1,1))/vjacon
c define the matrix b
      b(1,1)=dn1x
      b(1,3)=dn2x
      b(1,5)=dn3x
      b(1,7)=dn4x
c
      b(2,2)=dn1y
      b(2,4)=dn2y
      b(2,6)=dn3y
      b(2,8)=dn4y
c
      b(3,1)=dn1y
      b(3,2)=dn1x
      b(3,3)=dn2y
      b(3,4)=dn2x
      b(3,5)=dn3y
      b(3,6)=dn3x
      b(3,7)=dn4y
      b(3,8)=dn4x
c define the matrix sn
      sn(1,1)=shapn(1)
      sn(1,3)=shapn(2)
      sn(1,5)=shapn(3)
      sn(1,7)=shapn(4)
      sn(2,2)=shapn(1)
      sn(2,4)=shapn(2)
      sn(2,6)=shapn(3)
      sn(2,8)=shapn(4)
c define the matrix fmat1 on page 6 (2 x 2)
      fmat1(1,1)=(dn1x*fvx(1)+dn2x*fvx(2)+dn3x*fvx(3)+dn4x*fvx(4))
      fmat1(1,2)=(dn1y*fvx(1)+dn2y*fvx(2)+dn3y*fvx(3)+dn4y*fvx(4))
      fmat1(2,1)=(dn1x*fvy(1)+dn2x*fvy(2)+dn3x*fvy(3)+dn4x*fvy(4))
      fmat1(2,2)=(dn1y*fvy(1)+dn2y*fvy(2)+dn3y*fvy(3)+dn4y*fvy(4))
c determine the matrix fmat4 vx component
      fmat4(1)=
     .    ((fu-su)*(dn1x*fvx(1)+dn2x*fvx(2)+
     .              dn3x*fvx(3)+dn4x*fvx(4))+
     .     (fv-sv)*(dn1y*fvx(1)+dn2y*fvx(2)+
     .              dn3y*fvx(3)+dn4y*fvx(4)))
c determine the matrix fmat4 vy component
      fmat4(2)=
     .    ((fu-su)*(dn1x*fvy(1)+dn2x*fvy(2)+
     .              dn3x*fvy(3)+dn4x*fvy(4))+
     .     (fv-sv)*(dn1y*fvy(1)+dn2y*fvy(2)+
     .              dn3y*fvy(3)+dn4y*fvy(4)))
c define the matrix fmat2 on page 8 (2 x 8)
      fmat2(1,1)=(fu-su)*dn1x+(fv-sv)*dn1y
      fmat2(1,3)=(fu-su)*dn2x+(fv-sv)*dn2y
      fmat2(1,5)=(fu-su)*dn3x+(fv-sv)*dn3y
      fmat2(1,7)=(fu-su)*dn4x+(fv-sv)*dn4y
      fmat2(2,2)=fmat2(1,1)
      fmat2(2,4)=fmat2(1,3)
      fmat2(2,6)=fmat2(1,5)
      fmat2(2,8)=fmat2(1,7)
c determine the strain using previous velocity v^n
c (using previous modulus)
      fstrain(1)=dn1x*fvx(1)+dn2x*fvx(2)+
     .           dn3x*fvx(3)+dn4x*fvx(4)
      fstrain(2)=dn1y*fvy(1)+dn2y*fvy(2)+
     .           dn3y*fvy(3)+dn4y*fvy(4)
      fstrain(3)=dn1y*fvx(1)+dn2y*fvx(2)+
     .           dn3y*fvx(3)+dn4y*fvx(4)+
     .           dn1x*fvy(1)+dn2x*fvy(2)+
     .           dn3x*fvy(3)+dn4x*fvy(4)
      fstress(1)=2.*viscos*fstrain(1)
      fstress(2)=2.*viscos*fstrain(2)
      fstress(3)=  viscos*fstrain(3)
c refresh the modulus
      call fmodulus(thetaint)
c body force term
      do 500 i=1,4
c!S2 (B6b): body force integral needs the Jacobian; as printed the nodal force
c!    was rho*g per Gauss point (~7e4 N) instead of rho*g*dA (~1e-2 N) -> v ~ 1e8 m/s
      fsource(2*i)=fsource(2*i)-sn(2,2*i)*fdensity*9.81*vjacon
500   continue
c accumulate the submatrix
      do 200 i=1,8
c inertia term on the right hand side
      fin2(i)=fin2(i)+fdensity*(sn(1,i)*fu+sn(2,i)*fv)*vjacon
      do 210 j=1,8
      do 220 k=1,3
      do 230 l=1,3
c formulate the submatrix associated with displacement increment
c 8 x 8
      fk(i,j)=fk(i,j)+b(k,i)*fmode(k,l)*b(l,j)*vjacon
230   continue
220   continue
      do 240 k=1,2
c inertia term on left hand side
      fin1(i,j)=fin1(i,j)+fdensity*sn(k,i)*sn(k,j)*vjacon
      do 250 l=1,2
      fk1(i,j)=fk1(i,j)+fdensity*sn(k,i)*fmat1(k,l)*sn(l,j)*vjacon
250   continue
      fk2(i,j)=fk2(i,j)+fdensity*sn(k,i)*fmat2(k,j)*vjacon
240   continue
210   continue
c
      do 260 k=1,3
      fk3(i)=fk3(i)+b(k,i)*fstress(k)*vjacon
260   continue
c!RESTORED (B5): SFORCE term (3.43) was commented out in the listing
      do 270 k=1,2
      fk4(i)=fk4(i)+fdensity*sn(k,i)*fmat4(k)*vjacon
270   continue
c
200   continue
70    continue
60    continue
      return
      end
c
c
      subroutine pressure(x,y,theta)
      implicit double precision (a-h,o-z)
      dimension x(4),y(4),derin(2,4),b(3,8),pmode(3,3),vjn(2,2),theta(4),
     .      u(8)
      common/f_link/svx(4),svy(4),fvx(4),fvy(4),fin1(8,8),fin2(8),
     .            fk(8,8),fk1(8,8),fk2(8,8),fk3(8),fk4(8),fsource(8)
      common/fconst/fmode(3,3),viscos,dlambda
      strainxx=0.
      strainyy=0.
      thetaint=0.25*(theta(1)+theta(2)+theta(3)+theta(4))
      call fmodulus(thetaint)
      u(1)=fvx(1)
      u(2)=fvy(1)
      u(3)=fvx(2)
      u(4)=fvy(2)
      u(5)=fvx(3)
      u(6)=fvy(3)
      u(7)=fvx(4)
      u(8)=fvy(4)
      pmode(1,1)=dlambda
      pmode(1,2)=dlambda
      pmode(1,3)=0.
      pmode(2,1)=dlambda
      pmode(2,2)=dlambda
      pmode(2,3)=0.
      pmode(3,1)=0.
      pmode(3,2)=0.
      pmode(3,3)=0.
c the derivatives using usual shape functions  n
      derin(1,1)=-0.25
      derin(1,2)= 0.25
      derin(1,3)= 0.25
      derin(1,4)=-0.25
c
      derin(2,1)=-0.25
      derin(2,2)=-0.25
      derin(2,3)= 0.25
      derin(2,4)= 0.25
c initilize the jacobian matrix
      do 81 i=1,2
      do 91 j=1,2
      vjn(i,j)=0.
91    continue
81    continue
c define jacobian components
      do 101 nn=1,4
c jacobian of usual shape functions
      vjn(1,1)=vjn(1,1)+derin(1,nn)*x(nn)
      vjn(1,2)=vjn(1,2)+derin(1,nn)*y(nn)
      vjn(2,1)=vjn(2,1)+derin(2,nn)*x(nn)
      vjn(2,2)=vjn(2,2)+derin(2,nn)*y(nn)
101   continue
c calculate the jacobian $ bold j$
      vjacon=vjn(1,1)*vjn(2,2)-vjn(1,2)*vjn(2,1)
c derivatives
      dn1x= (derin(1,1)*vjn(2,2)-derin(2,1)*vjn(1,2))/vjacon
      dn2x= (derin(1,2)*vjn(2,2)-derin(2,2)*vjn(1,2))/vjacon
      dn3x= (derin(1,3)*vjn(2,2)-derin(2,3)*vjn(1,2))/vjacon
      dn4x= (derin(1,4)*vjn(2,2)-derin(2,4)*vjn(1,2))/vjacon
      dn1y=(-derin(1,1)*vjn(2,1)+derin(2,1)*vjn(1,1))/vjacon
      dn2y=(-derin(1,2)*vjn(2,1)+derin(2,2)*vjn(1,1))/vjacon
      dn3y=(-derin(1,3)*vjn(2,1)+derin(2,3)*vjn(1,1))/vjacon
      dn4y=(-derin(1,4)*vjn(2,1)+derin(2,4)*vjn(1,1))/vjacon
c define the matrix b
      b(1,1)=dn1x
      b(1,3)=dn2x
      b(1,5)=dn3x
      b(1,7)=dn4x
c
      b(2,2)=dn1y
      b(2,4)=dn2y
      b(2,6)=dn3y
      b(2,8)=dn4y
c
      b(3,1)=dn1y
      b(3,2)=dn1x
      b(3,3)=dn2y
      b(3,4)=dn2x
      b(3,5)=dn3y
      b(3,6)=dn3x
      b(3,7)=dn4y
      b(3,8)=dn4x
c accumulate the submatrix
      do 200 i=1,8
      do 210 j=1,8
      do 220 k=1,3
      do 230 l=1,3
c formulate the submatrix associated with displacement increment
c 8 x 8
      fk(i,j)=fk(i,j)+b(k,i)*pmode(k,l)*b(l,j)*vjacon
230   continue
220   continue
210   continue
      strainxx=strainxx+b(1,i)*u(i)
      strainyy=strainyy+b(2,i)*u(i)
200   continue
c previous pressure formulation
      p=-dlambda*(strainxx+strainyy)*vjacon
      do 240 i=1,8
      fk3(i)=fk3(i)+(b(1,i)+b(2,i))*p
240   continue
      return
      end
c
c
      subroutine ftension(x1,y1,x2,y2,t1,t2,f1,f2)
      implicit double precision (a-h,o-z)
      dimension xi(0:2),shapn(2)
      common/ftn_/ften(2)
c surface tension coefficient kg/(sec^2 K)  (pa/s)
c!S2: positive surface-tension temperature coefficient case (Fig 8.15, 8.16b, 8.17b, 8.19)
      data cften/+0.49e-03/
      data xi/ 0.,-0.57735026,0.57735026/
      ften(1)=0.
      ften(2)=0.
      slope=(t2-t1)/(x2-x1)
      vjacon=abs(x1-x2)/2.
      const=slope*cften*vjacon
c     const=(t1+t2)/2.*vjacon
      do 10 ixi=1,2
      shapn(1)=0.5*(1.-xi(ixi))
      shapn(2)=0.5*(1.+xi(ixi))
      ften(1)=ften(1)+shapn(1)*const
      ften(2)=ften(2)+shapn(2)*const
10    continue
      return
      end
c
c
c
      subroutine fmodulus(theta0)
      implicit double precision (a-h,o-z)
      character*50 id,tpath,eppath,cctpath,coupath,pcase,matpath,nrun,
     .         nvid,pnvid,cname,epcase
      common/path/id,tpath,eppath,cctpath,coupath,pcase,matpath,nrun,
     .         nvid,pnvid,cname,epcase
      common/t/ne,inode,stemp,ftemp
      common/fconst/fmode(3,3),viscos,dlambda
c unit (pa )
      stemp0=stemp
      theta=theta0-273.
      viscos0=0.3699e-03
      dlambda=1.0000000000e10
      viscos=viscos0*exp(41.4e03/(8.3144*(theta)))
      if(matpath.eq.'constant')viscos=viscos0
      if(theta.le.stemp0)viscos=0.66666e10
      fmode(1,1)=2.*viscos
      fmode(1,2)=0.
      fmode(2,1)=0.
      fmode(2,2)=2.*viscos
      fmode(3,3)=viscos
      return
      end
c
c
      subroutine sreform
      implicit double precision (a-h,o-z)
      external shape
      parameter(nmax=225,nemax=196,nbmax=60)
      character*50 id,tpath,eppath,cctpath,coupath,pcase,matpath,nrun,
     .         nvid,pnvid,cname,epcase
      common/path/id,tpath,eppath,cctpath,coupath,pcase,matpath,nrun,
     .         nvid,pnvid,cname,epcase
      common/shp_/xcod(nmax),ycod(nmax),iel(nemax,4)
      common/geometry/nnode,nelem,time,dtime,beta,nbc,nbcq,nbct,ierr
      common/temperature/theta(nmax),gtheta(nmax),ptheta(nmax),
     .            dtheta(nmax),ptk3(nmax),tk3(nmax)
      common/phs_/strnph(nmax),pstrnph(nmax),dstrnph(nmax),dvf(nmax),
     .         va(nmax),vb(nmax),vf(nmax),vp(nmax),vm(nmax),tmax(nmax)
      common/sconst/emode(3,3),rmu,rlambda,e,poisson,bulk,expcof
      common/solid/su(2*nmax),du(2*nmax),psu(2*nmax)
      common/vol_/sfrac(nmax),ffrac(nmax),sdensity(nmax),fdensity(nmax)
      common/s_stress/ssigmxx(nemax,4),ssigmyy(nemax,4),
     .            ssigmxy(nemax,4),ssigmzz(nemax,4)
      common/s_strain/dstrnxx(nemax,4),dstrnyy(nemax,4),
     .            dstrnxy(nemax,4),dstrnzz(nemax,4),
     .            dstrnexx(nemax,4),dstrneyy(nemax,4),
     .            dstrnexy(nemax,4),dstrnezz(nemax,4),
     .            dstrnpxx(nemax,4),dstrnpyy(nemax,4),
     .            dstrnpxy(nemax,4),dstrnpzz(nemax,4),pwork(nemax,4)
      common/tstrain/tstrnexx(nemax,4),tstrneyy(nemax,4),
     .            tstrnexy(nemax,4),tstrnezz(nemax,4),
     .            tstrnpxx(nemax,4),tstrnpyy(nemax,4),
     .            tstrnpxy(nemax,4),tstrnpzz(nemax,4),
     .            tstrnxx(nemax,4),tstrnyy(nemax,4),
     .            tstrnxy(nemax,4),
     .            p_zone(nemax,4)
      common/back/omegaxx(nemax,4),omegayy(nemax,4),
     .            omegaxy(nemax,4),omegazz(nemax,4)
      common/t/ne,inode,stemp,ftemp
      expcof=1.17e-05
c calculate the incremental total strains for every element
      do 40 ne=1,nelem
c calculating the parameters for every integrating point
      do 50 inode=1,4
      dstrnpxx(ne,inode)=0.
      dstrnpyy(ne,inode)=0.
      dstrnpxy(ne,inode)=0.
      dstrnpzz(ne,inode)=0.
      p_zone(ne,inode)=0.
      devitxx=0.
      devityy=0.
      devitxy=0.
      devitzz=0.
c interpolating the solid volume fraction
      volumein=shape(inode,xcod(iel(ne,1)),ycod(iel(ne,1)),
     .                 xcod(iel(ne,2)),ycod(iel(ne,2)),
     .                 xcod(iel(ne,3)),ycod(iel(ne,3)),
     .                 xcod(iel(ne,4)),ycod(iel(ne,4)),
     .                 sfrac(iel(ne,1)),sfrac(iel(ne,2)),
     .                 sfrac(iel(ne,3)),sfrac(iel(ne,4)))
c store previous total strain
      pstrnxx=tstrnxx(ne,inode)
      pstrnyy=tstrnyy(ne,inode)
      pstrnxy=tstrnxy(ne,inode)
      call evalue(inode,xcod(iel(ne,1)),ycod(iel(ne,1)),
     .                 xcod(iel(ne,2)),ycod(iel(ne,2)),
     .                 xcod(iel(ne,3)),ycod(iel(ne,3)),
     .                 xcod(iel(ne,4)),ycod(iel(ne,4)),
     .            su(2*iel(ne,1)-1),su(2*iel(ne,1)),
     .            su(2*iel(ne,2)-1),su(2*iel(ne,2)),
     .            su(2*iel(ne,3)-1),su(2*iel(ne,3)),
     .            su(2*iel(ne,4)-1),su(2*iel(ne,4)),
     .            tstrnxx(ne,inode),tstrnyy(ne,inode),
     .            tstrnxy(ne,inode))
c calculating the parameters for every integrating point
c evaluate the incremental total strains on the integrating points
c everytime determine one point
c 4*ne-3 = xx component
c 4*ne-2 = yy component
c 4*ne-1 = xy component
c 4*ne   = zz component
c ordering the number of the component
c inode=four node no.
c
c  4-----3
c  |     |
c  |     |
c  1-----2
c
c calculating the temperature on the integrating point
      thetaint=shape(inode,xcod(iel(ne,1)),ycod(iel(ne,1)),
     .                 xcod(iel(ne,2)),ycod(iel(ne,2)),
     .                 xcod(iel(ne,3)),ycod(iel(ne,3)),
     .                 xcod(iel(ne,4)),ycod(iel(ne,4)),
     .                 theta(iel(ne,1)),theta(iel(ne,2)),
     .                 theta(iel(ne,3)),theta(iel(ne,4)))
      dthetain=shape(inode,xcod(iel(ne,1)),ycod(iel(ne,1)),
     .                 xcod(iel(ne,2)),ycod(iel(ne,2)),
     .                 xcod(iel(ne,3)),ycod(iel(ne,3)),
     .                 xcod(iel(ne,4)),ycod(iel(ne,4)),
     .                 dtheta(iel(ne,1)),dtheta(iel(ne,2)),
     .                 dtheta(iel(ne,3)),dtheta(iel(ne,4)))
c calculating the incremental thermal strains
c#######
      dstrnth0=expcof*dthetain
c     dstrnth0=0.
c calculating the incremental phase transformation strains
      if(cctpath.eq.'phase')then
      dphase0=volumein*shape(inode,
     .                 xcod(iel(ne,1)),ycod(iel(ne,1)),
     .                 xcod(iel(ne,2)),ycod(iel(ne,2)),
     .                 xcod(iel(ne,3)),ycod(iel(ne,3)),
     .                 xcod(iel(ne,4)),ycod(iel(ne,4)),
     .                 dstrnph(iel(ne,1)),dstrnph(iel(ne,2)),
     .                 dstrnph(iel(ne,3)),dstrnph(iel(ne,4)))
      end if
      if(cctpath.eq.'no phase')then
      dphase0=0
      end if
c interpolating x and y
c check for inhomogeneous problem
c     xx=shape(inode,xcod(iel(ne,1)),ycod(iel(ne,1)),
c    .                 xcod(iel(ne,2)),ycod(iel(ne,2)),
c    .                 xcod(iel(ne,3)),ycod(iel(ne,3)),
c    .                 xcod(iel(ne,4)),ycod(iel(ne,4)),
c    .                 xcod(iel(ne,1)),xcod(iel(ne,2)),
c    .                 xcod(iel(ne,3)),xcod(iel(ne,4)))
c     yy=shape(inode,xcod(iel(ne,1)),ycod(iel(ne,1)),
c    .                 xcod(iel(ne,2)),ycod(iel(ne,2)),
c    .                 xcod(iel(ne,3)),ycod(iel(ne,3)),
c    .                 xcod(iel(ne,4)),ycod(iel(ne,4)),
c    .                 ycod(iel(ne,1)),ycod(iel(ne,2)),
c    .                 ycod(iel(ne,3)),ycod(iel(ne,4)))
      call smodulus(thetaint,xx,yy)
      if(pcase.eq.'plane strain')then
      dstrnth=dstrnth0*(1.+poisson)
      strnth=expcof*(thetaint-300.)*(1.+poisson)
      dphase =dphase0*(1.+poisson)
c check for inhomogeneous problem
c 0.044*0.15=6.6e-03
c     r=sqrt(xx*xx+yy*yy)
c     if(r.le.1.e-02)then
c     dphase0=6.6e-03
c     dphase=dphase0*(1.+poisson)
c     end if
      end if
c determine the total strain increments***************
      dstrnxx(ne,inode)=tstrnxx(ne,inode)-pstrnxx
      dstrnyy(ne,inode)=tstrnyy(ne,inode)-pstrnyy
      dstrnxy(ne,inode)=tstrnxy(ne,inode)-pstrnxy
c determine the volumeric strain rate
      vdep=0.3333333333*(
     .dstrnxx(ne,inode)+dstrnyy(ne,inode)+dstrnzz(ne,inode))
c determine the deviatoric strain rate
      ddepxx=(dstrnxx(ne,inode)-vdep)/dtime
      ddepyy=(dstrnyy(ne,inode)-vdep)/dtime
      ddepxy=(dstrnxy(ne,inode)     )/dtime
      ddepzz=(dstrnzz(ne,inode)-vdep)/dtime
c determine the effective deviatoric strain rate D2
      dotep=sqrt(0.6666666666*
     .(ddepxx*ddepxx+ddepyy*ddepyy+ddepzz*ddepzz+2.*ddepxy*ddepxy))
c if thermoelastic only, do not go to unified subroutine
c if the effective deviatoric strain rate is too small,no plastic occurs
      if(eppath.eq.'thermoelastic'.or.dotep.le.1.e-30)then
c if only elastic not plastic zone
      p_zone(ne,inode)=0.
c determine the elastic strain component
c (only used for couple thermal eq.)
      dstrnexx(ne,inode)=dstrnxx(ne,inode)-dstrnth0-dphase0
      dstrneyy(ne,inode)=dstrnyy(ne,inode)-dstrnth0-dphase0
      dstrnexy(ne,inode)=dstrnxy(ne,inode)
      dstrnezz(ne,inode)=dstrnzz(ne,inode)-dstrnth0-dphase0
c two dimensional strain/stress relation "dep" doesn't mean elastic strain
      depxx=dstrnxx(ne,inode)-dstrnth-dphase
      depyy=dstrnyy(ne,inode)-dstrnth-dphase
      depxy=dstrnxy(ne,inode)
c component of stress
      ssigmxx(ne,inode)=ssigmxx(ne,inode)+emode(1,1)*depxx+
     .                        emode(1,2)*depyy
      ssigmyy(ne,inode)=ssigmyy(ne,inode)+emode(2,1)*depxx+
     .                        emode(2,2)*depyy
      ssigmxy(ne,inode)=ssigmxy(ne,inode)+emode(3,3)*depxy*2.
      if(pcase.eq.'plane strain')
     .ssigmzz(ne,inode)=ssigmzz(ne,inode)+poisson*
     . ((emode(1,1)+emode(2,1))*depxx+(emode(1,2)+emode(2,2))*depyy)-
     . e*(dstrnth0+dphase0)
      end if
c if thermoviscoplastic state, enter unified theory
      if(eppath.eq.'thermoviscoplastic'.and.dotep.gt.1.e-30)then
c substract dilatation strain (a)
      dstrnt1=dstrnxx(ne,inode)-dstrnth0-dphase0
      dstrnt2=dstrnyy(ne,inode)-dstrnth0-dphase0
      dstrnt3=dstrnxy(ne,inode)
      dstrnt4=dstrnzz(ne,inode)-dstrnth0-dphase0
      if(volumein.le.1.e-02.or.
     .(dmax1(abs(dstrnt1),abs(dstrnt2),
     .      abs(dstrnt3),abs(dstrnt4)))/dtime.ge.1.)then
      vstrain=0.3333333333*(
     .   tstrnxx(ne,inode)+tstrnyy(ne,inode))
      tstrnpxx(ne,inode)=tstrnxx(ne,inode)-vstrain
      tstrnpyy(ne,inode)=tstrnyy(ne,inode)-vstrain
      tstrnpxy(ne,inode)=tstrnxy(ne,inode)
      tstrnpzz(ne,inode)=                 -vstrain
      tstrnexx(ne,inode)=
     .    tstrnxx(ne,inode)-tstrnpxx(ne,inode)-expcof*(thetaint-300.)
      tstrneyy(ne,inode)=
     .    tstrnyy(ne,inode)-tstrnpyy(ne,inode)-expcof*(thetaint-300.)
      tstrnexy(ne,inode)=
     .    tstrnxy(ne,inode)-tstrnpxy(ne,inode)
      tstrnezz(ne,inode)=
     .    -tstrnpzz(ne,inode)-expcof*(thetaint-300.)
      vestrain=(
     .    tstrnexx(ne,inode)+tstrneyy(ne,inode)+tstrnezz(ne,inode))
      ssigmxx(ne,inode)=2.*rmu*tstrnexx(ne,inode)+rlambda*vestrain
      ssigmyy(ne,inode)=2.*rmu*tstrneyy(ne,inode)+rlambda*vestrain
      ssigmxy(ne,inode)=2.*rmu*tstrnexy(ne,inode)
      ssigmzz(ne,inode)=2.*rmu*tstrnezz(ne,inode)+rlambda*vestrain
      go to 50
      else
      call unified(pwork(ne,inode),thetaint,dtime,time-dtime,
     .            dstrnt1,dstrnt2,dstrnt3,dstrnt4,
     .            dstrnpxx(ne,inode),dstrnpyy(ne,inode),
     .            dstrnpxy(ne,inode),dstrnpzz(ne,inode),
     .             ssigmxx(ne,inode), ssigmyy(ne,inode),
     .             ssigmxy(ne,inode), ssigmzz(ne,inode),
     .             omegaxx(ne,inode), omegayy(ne,inode),
     .             omegaxy(ne,inode), omegazz(ne,inode))
c determine the elastic strain increment (a)
      dstrnexx(ne,inode)=dstrnt1-dstrnpxx(ne,inode)
      dstrneyy(ne,inode)=dstrnt2-dstrnpyy(ne,inode)
      dstrnexy(ne,inode)=dstrnt3-dstrnpxy(ne,inode)
      dstrnezz(ne,inode)=dstrnt4-dstrnpzz(ne,inode)
c accumulate the total elastic strain and plastic strain
      tstrnexx(ne,inode)=tstrnexx(ne,inode)+dstrnexx(ne,inode)
      tstrneyy(ne,inode)=tstrneyy(ne,inode)+dstrneyy(ne,inode)
      tstrnexy(ne,inode)=tstrnexy(ne,inode)+dstrnexy(ne,inode)
      tstrnezz(ne,inode)=tstrnezz(ne,inode)+dstrnezz(ne,inode)
c plastic increment strain rate
      dotvp=sqrt(0.666666666*(dstrnpxx(ne,inode)*dstrnpxx(ne,inode)+
     .    dstrnpyy(ne,inode)*dstrnpyy(ne,inode)+
     . 2.*dstrnpxy(ne,inode)*dstrnpxy(ne,inode)+
     .    dstrnpzz(ne,inode)*dstrnpzz(ne,inode)))/dtime
c total plastic strain
      tstrnpxx(ne,inode)=tstrnpxx(ne,inode)+dstrnpxx(ne,inode)
      tstrnpyy(ne,inode)=tstrnpyy(ne,inode)+dstrnpyy(ne,inode)
      tstrnpxy(ne,inode)=tstrnpxy(ne,inode)+dstrnpxy(ne,inode)
      tstrnpzz(ne,inode)=tstrnpzz(ne,inode)+dstrnpzz(ne,inode)
c effective plastic strain
      efstrnp=sqrt(0.6666666666*(tstrnpxx(ne,inode)*tstrnpxx(ne,inode)+
     .    tstrnpyy(ne,inode)*tstrnpyy(ne,inode)+
     . 2.*tstrnpxy(ne,inode)*tstrnpxy(ne,inode)+
     .    tstrnpzz(ne,inode)*tstrnpzz(ne,inode)))
c plastic strain + elastic strain
      strnepxx=tstrnexx(ne,inode)+tstrnpxx(ne,inode)
      strnepyy=tstrneyy(ne,inode)+tstrnpyy(ne,inode)
      strnepxy=tstrnexy(ne,inode)+tstrnpxy(ne,inode)
      strnepzz=tstrnezz(ne,inode)+tstrnpzz(ne,inode)
c effective plastic strain + elastic strain
      efstrnep=sqrt(0.6666666666*(strnepxx*strnepxx+
     .    strnepyy*strnepyy+2.*strnepxy*strnepxy+
     .    strnepzz*strnepzz))
c effective elastic strain
      vstrain=0.3333333333*(tstrnexx(ne,inode)+tstrneyy(ne,inode)+
     .                 tstrnezz(ne,inode))
      etstrnexx=tstrnexx(ne,inode)-vstrain
      etstrneyy=tstrneyy(ne,inode)-vstrain
      etstrnexy=tstrnexy(ne,inode)
      etstrnezz=tstrnezz(ne,inode)-vstrain
      efstrne=sqrt(0.6666666666*(etstrnexx*etstrnexx+
     .                    etstrneyy*etstrneyy+
     .                 2.*etstrnexy*etstrnexy+
     .                    etstrnezz*etstrnezz))
      p_zone(ne,inode)=efstrnp/(efstrnp+efstrne)
c%%%%%%%%%%%%%%%above for test
      end if
      end if
50    continue
40    continue
      return
      end
c
c
c
c
c file const.f
      subroutine unified(cpwork,theta,dt0,time0,
     .            dstrnt1,dstrnt2,dstrnt3,dstrnt4,
     .            dstrnp1,dstrnp2,dstrnp3,dstrnp4,
     .            psigma1,psigma2,psigma3,psigma4,
     .            omega1 , omega2, omega3, omega4)
      implicit double precision (a-h,o-z)
      dimension dotstrnt(4),dstrne(4),dstrnp(4),psigma(4),dsigma(4),
     .      pdevit(4),dst(4)
      character*50 id,tpath,eppath,cctpath,coupath,pcase,matpath,nrun,
     .         nvid,pnvid,cname,epcase
      common/new_guess/guessvp(4),dstrainp(4),csigma(4),
     .         cdevit(4),dt,omega(4),pomega(4)
      common/path/id,tpath,eppath,cctpath,coupath,pcase,matpath,nrun,
     .         nvid,pnvid,cname,epcase
      common/sconst/emode(3,3),rmu,rlambda,e,poisson,bulk,expcof
      common/t/ne,inode,stemp,ftemp
      character*20 pass
      start=cputime(0.0)
c determine the elastic and material constants first
      call smodulus(theta,0.,0.)
      call cbodner(theta)
      call cwalker(theta)
c set up the min and max iteration time
      minit=2
      maxit=4
      iterate=0
      ireset=0
c set up the allowance
      eps=1.e-03
c store the current stress component
      psigma(1)=psigma1
      psigma(2)=psigma2
      psigma(3)=psigma3
      psigma(4)=psigma4
c initialize csigma
      csigma(1)=0.
      csigma(2)=0.
      csigma(3)=0.
      csigma(4)=0.
c replace the back stress
      pomega(1)=omega1
      pomega(2)=omega2
      pomega(3)=omega3
      pomega(4)=omega4
c store the current plastic work
      ppwork=cpwork
c set the constant total strain rates
      dotstrnt(1)=dstrnt1/dt0
      dotstrnt(2)=dstrnt2/dt0
      dotstrnt(3)=dstrnt3/dt0
      dotstrnt(4)=dstrnt4/dt0
c initlalize the local time increment
c according to our experience the (time increment)*(strain rate)~
c 0.001~0.005
c find the largest strain rate
      d1=abs(dotstrnt(1))
      d2=abs(dotstrnt(2))
      d3=abs(dotstrnt(3))
      d4=abs(dotstrnt(4))
      dotmax=dmax1(d1,d2,d3,d4)
c if the max strain rate is still too small don't even bother it
      if(abs(dotmax).le.1.e-10)go to 50
c assume the proper time increment
      dt=0.000001/abs(dotmax)
c if the proper time increment is larger than dt0/3., use dt0/3.
      if(dt.ge.dt0)dt=dt0
c initialize the total time increment for checking
      dtime=0.
      time=time0
c calculating the preious volumetric stress
      vstress=0.3333333333*(psigma(1)+psigma(2)+psigma(4))
c calculating the previous deviatoric stress
      pdevit(1)=psigma(1)-vstress
      pdevit(2)=psigma(2)-vstress
      pdevit(3)=psigma(3)
      pdevit(4)=psigma(4)-vstress
c initialize the guessing incremental viscoplastic strains
c constraint (2)
      do 100 i=1,4
c     guessvp(i)=ssign(pdevit(i))*1.e-05
      guessvp(i)=dstrnp(i)*dt/dt0
      dstrnp(i)=0.
100   continue
c calculating the incremental elastic strains
20    do 110 i=1,4
      dstrne(i)=dotstrnt(i)*dt-guessvp(i)
110   continue
c calculating the incremental stresses
      vstrain=dstrne(1)+dstrne(2)+dstrne(4)
      dsigma(1)=2.*rmu*dstrne(1)+rlambda*vstrain
      dsigma(2)=2.*rmu*dstrne(2)+rlambda*vstrain
      dsigma(3)=2.*rmu*dstrne(3)
c plane strain
      if(pcase.eq.'plane strain')
     .dsigma(4)=2.*rmu*dstrne(4)+rlambda*vstrain
c plane stress
      if(pcase.eq.'plane stress')
     .dsigma(4)=0.
c accumulating the incremental stress to the total stress
      do 120 i=1,4
      csigma(i)=psigma(i)+dsigma(i)
120   continue
c calculating the volumetric stress
      vstress=0.3333333333*(csigma(1)+csigma(2)+csigma(4))
c calculate the deviatoric stresses
      cdevit(1)=csigma(1)-vstress
      cdevit(2)=csigma(2)-vstress
      cdevit(3)=csigma(3)
      cdevit(4)=csigma(4)-vstress
c calculate the efficitive stress effstrs
      if(epcase.eq.'bodner')call bodner(cpwork,ppwork)
c      if(epcase.eq.'walker')call walker2
      if(epcase.eq.'walker')call walker
c checking the convergence
c if all component are converge, move to next iteration
c set up some limit values to avoid the divergence if one of the
c dstraint is zero
      error=0.
      do 130 i=1,4
      dst(i)=guessvp(i)
      if(abs(guessvp(i)).le.1.e-30)dst(i)=1.
      error=error+((dstrainp(i)-guessvp(i))*(dstrainp(i)-guessvp(i))/
     .            (dst(i)*dst(i)))
130   continue
      if(error.lt.eps)then
c if convergent, sum up the time increment
      dtime=dtime+dt
      time=time+dt
c check the elastic strains
c reset the guessing value by calculating value and recalculate
c constraint (2)
      do 140 i=1,4
      guessvp(i)=dstrainp(i)
c acculutating the total incremental viscoplastic strains
      dstrnp(i)=dstrnp(i)+dstrainp(i)
c replace the back stress
      pomega(i)=omega(i)
c replace the previous stress by current stress
      psigma(i)=csigma(i)
140   continue
c replace the plastic work
      ppwork=cpwork
c if convergent fast, double the time increment
c accumulate the current interation values
      if(iterate.le.minit)then
      pass='converge fast'
c     print*,'pass ',pass
      dt=2.*dt
      end if
      if(iterate.gt.minit)then
      pass='converge'
c     print*,'pass ',pass
      end if
      if(abs(dtime-dt0).le.1.e-10)go to 50
c check if the next time increment exceeds the dt0
      if((dtime+dt).gt.dt0)dt=dt0-dtime
      iterate=0
      go to 20
c if not converge, then jump to this point
      else
c if not converge check if the max. iteration time is reached
c if not reset the guessing values by calculated values
c and calculate again
      if(iterate.le.maxit)then
      pass='not converge yet'
c     print*,'pass ',pass
c reset the guessing value by calculating value and recalculate
c constraint (2)
      do 150 i=1,4
      guessvp(i)=dstrainp(i)
150   continue
      iterate=iterate+1
      go to 20
      end if
c if the max. iteration time is reached, reset the value and cut the
c time increment
      if(iterate.gt.maxit)then
      pass='reset'
      stop=cputime(0.0)
      if((stop-start).ge.5*60.)then
      open(41,file='unified.out')
      print*,'the unified subroutine doesnt converge'
      write(41,*)ne,inode,stemp,theta,ftemp
      write(41,41)dotstrnt(1),dotstrnt(2),dotstrnt(3),dotstrnt(4)
      write(41,41)psigma(1),psigma(2),psigma(3),psigma(4)
      write(41,41)guessvp(1),guessvp(2),guessvp(3),guessvp(4)
      write(41,41)ireset,dtime,dt,time,ppwork
41    format(e10.4,3(',',e10.4))
      close(41)
      stop
      end if
c     print*,'pass ',pass
      dt=dt/2.
      ireset=ireset+1
      iterate=0
c restart guessing the incremental viscoplastic strains
c calculating the preious volumetric stress
      vstress=0.3333333333*(psigma(1)+psigma(2)+psigma(4))
c calculating the previous deviatoric stress
      pdevit(1)=psigma(1)-vstress
      pdevit(2)=psigma(2)-vstress
      pdevit(3)=psigma(3)
      pdevit(4)=psigma(4)-vstress
c initialize the guessing incremental viscoplastic strains
      do 160 i=1,4
      guessvp(i)=ssign(pdevit(i))*1.e-5
160   continue
      end if
      go to 20
      end if
50    dstrnp1=dstrnp(1)
      dstrnp2=dstrnp(2)
      dstrnp3=dstrnp(3)
      dstrnp4=dstrnp(4)
      psigma1=psigma(1)
      psigma2=psigma(2)
      psigma3=psigma(3)
      psigma4=psigma(4)
      omega1=omega(1)
      omega2=omega(2)
      omega3=omega(3)
      omega4=omega(4)
      return
      end



      subroutine bodner(cpwork,ppwork)
      implicit double precision (a-h,o-z)
      dimension devit(4)
      common/bconst/d0,z0,z1,m0,m1,n,al
      common/new_guess/guessvp(4),dstrainp(4),csigma(4),
     .          cdevit(4),dt,omega(4),pomega(4)
      real*8 m1,m0,n
      do 10 i=1,4
      devit(i)=cdevit(i)
10    continue
      effstrs=sqrt(1.5*(
     .devit(1)*devit(1)+devit(2)*devit(2)+devit(4)*devit(4)+
     .2.*devit(3)*devit(3)))
calculate the parameter vm to avoid overflow
      if(abs(al*cpwork).gt.1.e04)vm=m0
      if(abs(al*cpwork).lt.1.e-20)vm=m0+m1
      if(abs(al*cpwork).le.1.e04.and.abs(al*cpwork).ge.1.e-20)
     .vm=m0+m1*exp(-al*cpwork)
calculate the parameter cz to avoid overflow
c!PORT: original debug print disabled (one line per Bodner call fills the disk)
c     print*,'vm*cpwork',vm*cpwork
      if(abs(vm*cpwork).gt.1.e04)cz=z1
      if(abs(vm*cpwork).lt.1.e-20)cz=z0
      if(abs(vm*cpwork).le.1.e04.and.abs(vm*cpwork).ge.1.e-20)
     .cz=z1-(z1-z0)*exp(-vm*cpwork)
c aoid the limit value when effective stresses tend to zero
      if(effstrs.le.1.e-30.or.((cz/effstrs)**(2*n)*0.5).ge.1.e06)then
      do 20 i=1,4
      dstrainp(i)=0.
20    continue
      else

calculate the incremental plastic strains by Bodner-Partom equation
      dcoeff=dt*sqrt(3.)*d0*dexp(-(cz/effstrs)**(2*n)*0.5)/effstrs
      do 30 i=1,4
      dstrainp(i)=dcoeff*devit(i)
30    continue

      end if
c     accumulating the plastic work
      cpwork=ppwork+(csigma(1)*dstrainp(1))+
     .          (csigma(2)*dstrainp(2))+2.*
     .          (csigma(3)*dstrainp(3))+
     .          (csigma(4)*dstrainp(4))
      if(cpwork.gt.2000.)cpwork=2000.
      return
      end
c
c
      subroutine walker
      parameter(neq=4)
      implicit double precision (a-h,o-z)
      dimension param(50),y(4),devit(4)
      external bstress,divprk
      real*8 n2,n3,n4,n5,n6,n7,d1,d2,beta
      common/wconst/n2,n3,n4,n5,n6,n7,d1,d2,beta,r0
      common/new_guess/guessvp(4),dstrainp(4),csigma(4),
     .          cdevit(4),dt,omega(4),pomega(4)
c
c set the initial value of backstress
      do 5 i=1,4
      y(i)=pomega(i)
5     continue
      ido=1
      error=1.e-04
      param(10)=1.
      t=0.
c determine back stress omega_ij
      call divprk(ido,neq,bstress,t,dt,error,param,y)
      do 10 i=1,4
      omega(i)=y(i)
c determine the net deviator stress
c this devit is not real devit in the main program
      devit(i)=1.5*cdevit(i)-omega(i)
10    continue
      ido=3
      call divprk(ido,neq,bstress,t,dt,error,param,y)
c determine the dummy effective stress of s_ij prime (2./3.) is correct
      effstrs=sqrt(0.6666666666*(
     .    devit(1)*devit(1)+devit(2)*devit(2)+devit(4)*devit(4)+
     . 2.*devit(3)*devit(3)))
c determine the effective plastic strain increment
      gefstrnp=sqrt(0.6666666666*(
     .    guessvp(1)*guessvp(1)+guessvp(2)*guessvp(2)+
     .    guessvp(4)*guessvp(4)+
     . 2.*guessvp(3)*guessvp(3)))
c determine the hardening papameter
      d=d1-d2*exp(-n7*gefstrnp)
c calculate the ratio between epvp = c devit
      if((effstrs/d).ge.100.)then
      dcoeff=1.e-20
      else
      dcoeff=dt*(exp(effstrs/d)-1.)/(beta*effstrs)
      end if
c aoid the limit value when effective stresses tend to zero
      if(effstrs.le.1.e-30)then
      do 30 i=1,4
      dstrainp(i)=0.
30    continue
      else
c********************************************************
c calculate the incremental plastic strains by Walker equation
      do 40 i=1,4
      dstrainp(i)=dcoeff*devit(i)
40    continue
c********************************************************
      end if
      return
      end
c
c
      subroutine bstress(neq,t,y,yprime)
      implicit double precision (a-h,o-z)
      dimension y(neq),yprime(neq)
      common/wconst/n2,n3,n4,n5,n6,n7,d1,d2,beta,r0
      common/new_guess/guessvp(4),dstrainp(4),csigma(4),
     .          cdevit(4),dt,omega(4),pomega(4)
      real*8 n2,n3,n4,n5,n6,n7,d1,d2,beta
c determine the coefficient for back stress omega_ij
      gefstrnp=sqrt(0.6666666666*(
     .    guessvp(1)*guessvp(1)+guessvp(2)*guessvp(2)+
     .    guessvp(4)*guessvp(4)+
     . 2.*guessvp(3)*guessvp(3)))
      rdot=gefstrnp/dt
      if(rdot.le.1.e-20)then
      gamma=n6
      else
      gamma=(n3+n4*exp(-n5*abs(log(rdot/r0))))*rdot+n6
      end if
      do 10 i=1,4
      yprime(i)=n2*guessvp(i)/dt-y(i)*gamma
10    continue
      return
      end
c
c
      subroutine walker2
      parameter(neq=4)
      implicit double precision (a-h,o-z)
      dimension param(50),y(4),devit(4)
      external bstress,divprk
      real*8 n2,n3,n4,n5,n6,n7,d1,d2,beta
      common/wconst/n2,n3,n4,n5,n6,n7,d1,d2,beta,r0
      common/new_guess/guessvp(4),dstrainp(4),csigma(4),
     .          cdevit(4),dt,omega(4),pomega(4)
c set the initial value of backstress
c determine the coefficient for back stress omega_ij
      gefstrnp=sqrt(0.6666666666*(
     .    guessvp(1)*guessvp(1)+
     .    guessvp(2)*guessvp(2)+guessvp(4)*guessvp(4)+
     . 2.*guessvp(3)*guessvp(3)))
      rdot=gefstrnp/dt
      if(rdot.le.1.e-20)then
      const2=n6
      else
      const2=(n3+n4*exp(-n5*abs(log(rdot/r0))))*rdot+n6
      end if
      do 10 i=1,4
      const1=n2*guessvp(i)/dt
      omega(i)=const1/const2+exp(-const2*dt)*(pomega(i)-const1/const2)
c determine the net deviator stress
c this devit is not real devit in the main program
      devit(i)=1.5*cdevit(i)-omega(i)
10    continue
c determine the dummy effective stress of s_ij prime (2./3.) is correct
      effstrs=sqrt(0.6666666666*(
     .    devit(1)*devit(1)+devit(2)*devit(2)+devit(4)*devit(4)+
     . 2.*devit(3)*devit(3)))
c determine the effective plastic strain increment
      gefstrnp=sqrt(0.6666666666*(
     .    guessvp(1)*guessvp(1)+guessvp(2)*guessvp(2)+
     .    guessvp(4)*guessvp(4)+2.*guessvp(3)*guessvp(3)))
c determine the hardening papameter
      d=d1-d2*exp(-n7*gefstrnp)
c calculate the ratio between epvp = c devit
      if((effstrs/d).ge.100.)then
      dcoeff=1.e-20
      else
      dcoeff=dt*(exp(effstrs/d)-1.)/(beta*effstrs)
      end if
c aoid the limit value when effective stresses tend to zero
      if(effstrs.le.1.e-30)then
      do 30 i=1,4
      dstrainp(i)=0.
30    continue
      else
c********************************************************
c calculate the incremental plastic strains by Walker equation
      do 40 i=1,4
      dstrainp(i)=dcoeff*devit(i)
40    continue
c********************************************************
      end if
      return
      end
c
c
c
      subroutine cwalker(theta)
      implicit double precision (a-z)
      character*10 dummy
      real*8 n2,n3,n4,n5,n6,n7,d1,d2,beta
      common/wconst/n2,n3,n4,n5,n6,n7,d1,d2,beta,r0
      data
     .n2,    n3, n4, n5, n6,    n7, d1, d2, beta,r0/
     .2.41e06,2000.,0.,0.3117, 4.83e-02,0.,12.4,0.,1.73e21,1.e-04/
c from paper
c   .2.274e5,750,-250.,.6600,2.5e-4,18.0,4.823,2.067,
c   .1.d40,3.05e-05/
      return
      end
c
c
      subroutine cbodner(theta0)
      implicit double precision (a-h,o-z)
      character*50 id,tpath,eppath,cctpath,coupath,pcase,matpath,nrun,
     .          nvid,pnvid,cname,epcase
      common/path/id,tpath,eppath,cctpath,coupath,pcase,matpath,nrun,
     .          nvid,pnvid,cname,epcase
      common/sconst/emode(3,3),rmu,rlambda,e,poisson,bulk,expcof
      common/bconst/d0,z0,z1,m0,m1,n,al
      common/t/ne,inode,stemp,ftemp
      real*8 m1,m0,n
      theta=theta0-273.
      stemp0=stemp
      d0=10000.
      n=3.2
      m0=0.15
      m1=0.25
      al=0.0034
      z0=2700.
      z1=3000.
      if(theta.ge.stemp0.and.theta.lt.ftemp)then
      d0= 10000.+(10000.-1000.)/(stemp0-ftemp)*(theta-stemp0)
      end if
      if(theta.gt.ftemp)then
      d0=1000.
      end if
c power n
      if(theta.le.863.4)then
      n=1.055
      else
      n=-1.0524+2394.74/theta
      end if
c z0 parameter
      if(theta.le.838)then
      z0=2700.
      else
      z0=-4950+8.5E6/theta
      end if
      return
      end
c
c
      function ssign(x)
      implicit double precision(a-h,o-z)
      if(x.gt.0.)ssign=1.
      if(abs(x).le.1.e-50)ssign=0.
      if(x.lt.0.)ssign=-1.
      return
      end
c
c
c subroutine for nodal strain, stress in fluid phase
      subroutine freform
      implicit double precision (a-h,o-z)
      external shape
      parameter(nmax=225,nemax=196,nbmax=60)
      common/geometry/nnode,nelem,time,dtime,beta,nbc,nbcq,nbct,ierr
      common/shp_/xcod(nmax),ycod(nmax),iel(nemax,4)
      common/temperature/theta(nmax),gtheta(nmax),ptheta(nmax),
     .          dtheta(nmax),ptk3(nmax),tk3(nmax)
      common/vol_/sfrac(nmax),ffrac(nmax),sdensity(nmax),fdensity(nmax)
      common/fluid/fv(2*nmax),cfk(2*nmax),pfk(2*nmax)
      common/fconst/fmode(3,3),viscos,dlambda
      common/f_stress/fsigmxx(nemax,4),fsigmyy(nemax,4),
     .          fsigmxy(nemax,4),fsigmzz(nemax,4)
      common/f_strain/fstrnxx(nemax,4),fstrnyy(nemax,4),
     .          fstrnxy(nemax,4),fstrnzz(nemax,4)
c re-exam the fluid
c   do 10 i=1,nnode
c   if(ffrac(i).le.1.e-05)then
c   fv(2*i-1)=0.
c   fv(2*i  )=0.
c   end if
c 10  continue
c calculate the incremental total strains for every element
      do 40 ne=1,nelem
c calculating the parameters for every integrating point
      do 50 inode=1,4
c interpolating the fluid volume fraction
      fraction=shape(inode,xcod(iel(ne,1)),ycod(iel(ne,1)),
     .          xcod(iel(ne,2)),ycod(iel(ne,2)),
     .          xcod(iel(ne,3)),ycod(iel(ne,3)),
     .          xcod(iel(ne,4)),ycod(iel(ne,4)),
     .          ffrac(iel(ne,1)),ffrac(iel(ne,2)),
     .          ffrac(iel(ne,3)),ffrac(iel(ne,4)))
c evaluate the incremental total strains on the integrating points
c everytime determine one point
c 4*ne-3 = xx component
c 4*ne-2 = yy component
c 4*ne-1 = xy component
c 4*ne   = zz component
c ordering the number of the component
c inode=four node no.
c
c   4-----3
c   |     |
c   |     |
c   1-----2
c
      call evalue(inode,xcod(iel(ne,1)),ycod(iel(ne,1)),
     .               xcod(iel(ne,2)),ycod(iel(ne,2)),
     .               xcod(iel(ne,3)),ycod(iel(ne,3)),
     .               xcod(iel(ne,4)),ycod(iel(ne,4)),
     .          fv(2*iel(ne,1)-1),fv(2*iel(ne,1)),
     .          fv(2*iel(ne,2)-1),fv(2*iel(ne,2)),
     .          fv(2*iel(ne,3)-1),fv(2*iel(ne,3)),
     .          fv(2*iel(ne,4)-1),fv(2*iel(ne,4)),
     .          fstrnxx(ne,inode),fstrnyy(ne,inode),
     .          fstrnxy(ne,inode))
c determine the pressure
      if(inode.eq.1)
     .call pevalue(inode,xcod(iel(ne,1)),ycod(iel(ne,1)),
     .               xcod(iel(ne,2)),ycod(iel(ne,2)),
     .               xcod(iel(ne,3)),ycod(iel(ne,3)),
     .               xcod(iel(ne,4)),ycod(iel(ne,4)),
     .          fv(2*iel(ne,1)-1),fv(2*iel(ne,1)),
     .          fv(2*iel(ne,2)-1),fv(2*iel(ne,2)),
     .          fv(2*iel(ne,3)-1),fv(2*iel(ne,3)),
     .          fv(2*iel(ne,4)-1),fv(2*iel(ne,4)),
     .          p)
c     p=-dlambda*(fstrnxx(ne,inode)+fstrnyy(ne,inode))
c calculating the temperature on the integrating point
      thetaint=shape(inode,xcod(iel(ne,1)),ycod(iel(ne,1)),
     .               xcod(iel(ne,2)),ycod(iel(ne,2)),
     .               xcod(iel(ne,3)),ycod(iel(ne,3)),
     .               xcod(iel(ne,4)),ycod(iel(ne,4)),
     .               theta(iel(ne,1)),theta(iel(ne,2)),
     .               theta(iel(ne,3)),theta(iel(ne,4)))
      call fmodulus(thetaint)
      fsigmxx(ne,inode)=2.*viscos*fstrnxx(ne,inode)-p
      fsigmyy(ne,inode)=2.*viscos*fstrnyy(ne,inode)-p
      fsigmxy(ne,inode)=2.*viscos*fstrnxy(ne,inode)
50    continue
40    continue
      return
      end
c
c
      subroutine evalue(k,x1,y1,x2,y2,x3,y3,x4,y4,
     .               u1,v1,u2,v2,u3,v3,u4,v4,
     .               strainxx,strainyy,
     .               strainxy)
      implicit double precision (a-h,o-z)
      dimension xi(2),eta(2),x(4),y(4),u(8),bn(3,8),
     .          derin(2,4),vjn(2,2)
      data xi   / -0.57735026,0.57735026/
      data eta  / -0.57735026,0.57735026/
      x(1)=x1
      y(1)=y1
      x(2)=x2
      y(2)=y2
      x(3)=x3
      y(3)=y3
      x(4)=x4
      y(4)=y4
      u(1)=u1
      u(2)=v1
      u(3)=u2
      u(4)=v2
      u(5)=u3
      u(6)=v3
      u(7)=u4
      u(8)=v4
      strainxx=0.
      strainyy=0.
      strainxy=0.
      strainzz=0
c define the order of the point
      if(k.eq.1)then
      ixi =1
      ieta=1
      end if
      if(k.eq.2)then
      ixi =2
      ieta=1
      end if
      if(k.eq.3)then
      ixi =2
      ieta=2
      end if
      if(k.eq.4)then
      ixi =1
      ieta=2
      end if
c the derivatives using usual shape functions
      derin(1,1)=-(1.-eta(ieta))/4.
      derin(1,2)= (1.-eta(ieta))/4.
      derin(1,3)= (1.+eta(ieta))/4.
      derin(1,4)=-(1.+eta(ieta))/4.
c
      derin(2,1)=-(1.-xi(ixi))/4.
      derin(2,2)=-(1.+xi(ixi))/4.
      derin(2,3)= (1.+xi(ixi))/4.
      derin(2,4)= (1.-xi(ixi))/4.
c initilize the jacobian matrix
      do 50 i=1,2
      do 60 j=1,2
      vjn(i,j)=0.
60    continue
50    continue
c define jacobian components
      do 100 nn=1,4
c jacobian of usual shape functions
      vjn(1,1)=vjn(1,1)+derin(1,nn)*x(nn)
      vjn(1,2)=vjn(1,2)+derin(1,nn)*y(nn)
      vjn(2,1)=vjn(2,1)+derin(2,nn)*x(nn)
      vjn(2,2)=vjn(2,2)+derin(2,nn)*y(nn)
100   continue
c calculate the jacobian $ bold j$
      vjacon=vjn(1,1)*vjn(2,2)-vjn(1,2)*vjn(2,1)
c calculate the b matrix components $bold b$ using usual shape functions
c for xx component only
      bn(1,1)=(derin(1,1)*vjn(2,2)-derin(2,1)*vjn(1,2))/vjacon
      bn(1,2)=0.
      bn(1,3)=(derin(1,2)*vjn(2,2)-derin(2,2)*vjn(1,2))/vjacon
      bn(1,4)=0.
      bn(1,5)=(derin(1,3)*vjn(2,2)-derin(2,3)*vjn(1,2))/vjacon
      bn(1,6)=0.
      bn(1,7)=(derin(1,4)*vjn(2,2)-derin(2,4)*vjn(1,2))/vjacon
      bn(1,8)=0.
c for yy component only
      bn(2,1)=0.
      bn(2,2)=(-derin(1,1)*vjn(2,1)+derin(2,1)*vjn(1,1))/vjacon
      bn(2,3)=0.
      bn(2,4)=(-derin(1,2)*vjn(2,1)+derin(2,2)*vjn(1,1))/vjacon
      bn(2,5)=0.
      bn(2,6)=(-derin(1,3)*vjn(2,1)+derin(2,3)*vjn(1,1))/vjacon
      bn(2,7)=0.
      bn(2,8)=(-derin(1,4)*vjn(2,1)+derin(2,4)*vjn(1,1))/vjacon
c for xy component only
      bn(3,1)=(-derin(1,1)*vjn(2,1)+derin(2,1)*vjn(1,1))/vjacon
      bn(3,2)=( derin(1,1)*vjn(2,2)-derin(2,1)*vjn(1,2))/vjacon
      bn(3,3)=(-derin(1,2)*vjn(2,1)+derin(2,2)*vjn(1,1))/vjacon
      bn(3,4)=( derin(1,2)*vjn(2,2)-derin(2,2)*vjn(1,2))/vjacon
      bn(3,5)=(-derin(1,3)*vjn(2,1)+derin(2,3)*vjn(1,1))/vjacon
      bn(3,6)=( derin(1,3)*vjn(2,2)-derin(2,3)*vjn(1,2))/vjacon
      bn(3,7)=(-derin(1,4)*vjn(2,1)+derin(2,4)*vjn(1,1))/vjacon
      bn(3,8)=( derin(1,4)*vjn(2,2)-derin(2,4)*vjn(1,2))/vjacon
      do 40 i=1,8
      strainxx=strainxx+bn(1,i)*u(i)
      strainyy=strainyy+bn(2,i)*u(i)
      strainxy=strainxy+bn(3,i)*u(i)/2.
40    continue
      return
      end
c
c
      subroutine pevalue(k,x1,y1,x2,y2,x3,y3,x4,y4,
     .               u1,v1,u2,v2,u3,v3,u4,v4,p)
      implicit double precision (a-h,o-z)
      dimension xi(1),eta(1),x(4),y(4),u(8),bn(3,8),
     .          derin(2,4),vjn(2,2)
      common/fconst/fmode(3,3),viscos,dlambda
      data xi   / 0./
      data eta  / 0./
      x(1)=x1
      y(1)=y1
      x(2)=x2
      y(2)=y2
      x(3)=x3
      y(3)=y3
      x(4)=x4
      y(4)=y4
      u(1)=u1
      u(2)=v1
      u(3)=u2
      u(4)=v2
      u(5)=u3
      u(6)=v3
      u(7)=u4
      u(8)=v4
      strainxx=0.
      strainyy=0.
      p=0.
      ixi=1
      ieta=1
c the derivatives using usual shape functions
      derin(1,1)=-(1.-eta(ieta))/4.
      derin(1,2)= (1.-eta(ieta))/4.
      derin(1,3)= (1.+eta(ieta))/4.
      derin(1,4)=-(1.+eta(ieta))/4.
c
      derin(2,1)=-(1.-xi(ixi))/4.
      derin(2,2)=-(1.+xi(ixi))/4.
      derin(2,3)= (1.+xi(ixi))/4.
      derin(2,4)= (1.-xi(ixi))/4.
c initilize the jacobian matrix
      do 50 i=1,2
      do 60 j=1,2
      vjn(i,j)=0.
60    continue
50    continue
c define jacobian components
      do 100 nn=1,4
c jacobian of usual shape functions
      vjn(1,1)=vjn(1,1)+derin(1,nn)*x(nn)
      vjn(1,2)=vjn(1,2)+derin(1,nn)*y(nn)
      vjn(2,1)=vjn(2,1)+derin(2,nn)*x(nn)
      vjn(2,2)=vjn(2,2)+derin(2,nn)*y(nn)
100   continue
c calculate the jacobian $ bold j$
      vjacon=vjn(1,1)*vjn(2,2)-vjn(1,2)*vjn(2,1)
c calculate the b matrix components $bold b$ using usual shape functions
c for xx component only
      bn(1,1)=(derin(1,1)*vjn(2,2)-derin(2,1)*vjn(1,2))/vjacon
      bn(1,2)=0.
      bn(1,3)=(derin(1,2)*vjn(2,2)-derin(2,2)*vjn(1,2))/vjacon
      bn(1,4)=0.
      bn(1,5)=(derin(1,3)*vjn(2,2)-derin(2,3)*vjn(1,2))/vjacon
      bn(1,6)=0.
      bn(1,7)=(derin(1,4)*vjn(2,2)-derin(2,4)*vjn(1,2))/vjacon
      bn(1,8)=0.
c for yy component only
      bn(2,1)=0.
      bn(2,2)=(-derin(1,1)*vjn(2,1)+derin(2,1)*vjn(1,1))/vjacon
      bn(2,3)=0.
      bn(2,4)=(-derin(1,2)*vjn(2,1)+derin(2,2)*vjn(1,1))/vjacon
      bn(2,5)=0.
      bn(2,6)=(-derin(1,3)*vjn(2,1)+derin(2,3)*vjn(1,1))/vjacon
      bn(2,7)=0.
      bn(2,8)=(-derin(1,4)*vjn(2,1)+derin(2,4)*vjn(1,1))/vjacon
c for xy component only
      bn(3,1)=(-derin(1,1)*vjn(2,1)+derin(2,1)*vjn(1,1))/vjacon
      bn(3,2)=( derin(1,1)*vjn(2,2)-derin(2,1)*vjn(1,2))/vjacon
      bn(3,3)=(-derin(1,2)*vjn(2,1)+derin(2,2)*vjn(1,1))/vjacon
      bn(3,4)=( derin(1,2)*vjn(2,2)-derin(2,2)*vjn(1,2))/vjacon
      bn(3,5)=(-derin(1,3)*vjn(2,1)+derin(2,3)*vjn(1,1))/vjacon
      bn(3,6)=( derin(1,3)*vjn(2,2)-derin(2,3)*vjn(1,2))/vjacon
      bn(3,7)=(-derin(1,4)*vjn(2,1)+derin(2,4)*vjn(1,1))/vjacon
      bn(3,8)=( derin(1,4)*vjn(2,2)-derin(2,4)*vjn(1,2))/vjacon
      do 40 i=1,8
      strainxx=strainxx+bn(1,i)*u(i)
      strainyy=strainyy+bn(2,i)*u(i)
40    continue
      p=-dlambda*(strainxx+strainyy)/4.
      return
      end
c
c
      function shape(k,x1,y1,x2,y2,x3,y3,x4,y4,
     .               data1,data2,data3,data4)
      implicit double precision (a-h,o-z)
      dimension x(4),y(4),xi(2),eta(2),shapn(4),data(4)
      data xi   / -0.57735026,0.57735026/
      data eta  / -0.57735026,0.57735026/
      x(1)=x1
      y(1)=y1
      x(2)=x2
      y(2)=y2
      x(3)=x3
      y(3)=y3
      x(4)=x4
      y(4)=y4
      data(1)=data1
      data(2)=data2
      data(3)=data3
      data(4)=data4
      shape=0.
c define the order of the point
      if(k.eq.1)then
      ixi =1
      ieta=1
      end if
      if(k.eq.2)then
      ixi =2
      ieta=1
      end if
      if(k.eq.3)then
      ixi =2
      ieta=2
      end if
      if(k.eq.4)then
      ixi =1
      ieta=2
      end if
      shapn(1)=(1.-xi(ixi))*(1.-eta(ieta))/4.
      shapn(2)=(1.+xi(ixi))*(1.-eta(ieta))/4.
      shapn(3)=(1.+xi(ixi))*(1.+eta(ieta))/4.
      shapn(4)=(1.-xi(ixi))*(1.+eta(ieta))/4.
      shape=data(1)*shapn(1)+data(2)*shapn(2)+
     .    data(3)*shapn(3)+data(4)*shapn(4)
      return
      end
c
c
      subroutine smodulus(theta0,x,y)
      implicit double precision (a-h,o-z)
      character*50 id,tpath,eppath,cctpath,coupath,pcase,matpath,nrun,
     .          nvid,pnvid,cname,epcase
      common/path/id,tpath,eppath,cctpath,coupath,pcase,matpath,nrun,
     .          nvid,pnvid,cname,epcase
      common/sconst/emode(3,3),rmu,rlambda,e,poisson,bulk,expcof
      common/t/ne,inode,stemp,ftemp
c constant material constant
c based on
c  E=3.e05
c  nu=0.3
      expcof=1.17e-05
      stemp0=stemp
      theta=theta0-273.
      rmu=1.15385e05
      bulk=2.5e05
      rlambda=bulk-0.6666666666*rmu
      poisson=(3.*bulk-2.*rmu)/(6.*bulk+2.*rmu)
      e=9.*bulk*rmu/(3.*bulk+rmu)
c
      if(theta.ge.stemp0.and.theta.lt.ftemp)then
      rmu=1.15385e05+(1.15385e05-1.e-04)/(stemp0-ftemp)*(theta-stemp0)
      bulk=2.5e05+(2.5e05-0.1e05)/(stemp0-ftemp)*(theta-stemp0)
      rlambda=bulk-0.6666666666*rmu
      poisson=(3.*bulk-2.*rmu)/(6.*bulk+2.*rmu)
      e=9.*bulk*rmu/(3.*bulk+rmu)
      end if
c
      if(theta.ge.ftemp)then
      rmu=1.e-04
      bulk=0.1e5
      rlambda=bulk-0.6666666666*rmu
      poisson=(3.*bulk-2.*rmu)/(6.*bulk+2.*rmu)
      e=9.*bulk*rmu/(3.*bulk+rmu)
      end if
c
c check for inhomogeneous problem
c    r=sqrt(x*x+y*y)
c    if(r.le.1.e-02)then
c    e=3.e05
c    poisson=0.3
c    end if
c    if(r.gt.1.e-02)then
c    e=2.e05
c    poisson=0.35
c    end if
c    rmu=e/(2.*(1.+poisson))
c plane strain relation
      if(pcase.eq.'plane strain')rlambda=rlambda
c plane stress relation
      if(pcase.eq.'plane stress')
     .rlambda=2.*rlambda*rmu/(2.*rmu+rlambda)
c elastic modulus for solid
      emode(1,1)=2.*rmu+rlambda
      emode(1,2)=rlambda
      emode(3,3)=rmu
      emode(1,3)=0.
      emode(2,3)=0.
c symmetric parts
      emode(2,1)=emode(1,2)
      emode(2,2)=emode(1,1)
      emode(3,1)=emode(1,3)
      emode(3,2)=emode(2,3)
      return
      end
c
c
      subroutine thermo(theta0)
      implicit double precision (a-h,o-z)
      character*50 id,tpath,eppath,cctpath,coupath,pcase,matpath,nrun,
     .          nvid,pnvid,cname,epcase
      common/path/id,tpath,eppath,cctpath,coupath,pcase,matpath,nrun,
     .          nvid,pnvid,cname,epcase
      common/geometry/nnode,nelem,time,dtime,beta,nbc,nbcq,nbct,ierr
      common/tconst/scond,fcond,scv,fcv,convection
      theta=theta0-273.
c coefficient of coefficient and convection (W/m^2 K)
      convection=48.41
      scond=46.1
      fcond=27.2
      if(time.ge.25.)convection=484.1
      if(matpath.eq.'constant')then
c heat conductivity W/(m K)
      scond=46.1
      fcond=27.2
c specific heat J/(kg m)
      scv=477.
      fcv=477.
      end if
      if(matpath.eq.'nonconstant')then
c heat conductiviey W/(m K)
      scond=tscond(theta)
c specific heat J/(kg m)
      scv=tscv(theta)
c!S2 (B4): fluid specific heat was never set in this branch (stays 0); thesis p.91 gives 795
      fcv=795.
      end if
      return
      end
c
c
      function tscond(theta)
      implicit double precision (a-h,o-z)
      if(theta.le.100.)tscond=46.1
      if(theta.gt.100..and.theta.le.800.)tscond=46.1-0.02728*(theta-100.)
      if(theta.ge.800.)tscond=27.
      return
      end
c
c
      function tscv(theta)
      implicit double precision (a-h,o-z)
      if(theta.le.100.)tscv=477.
      if(theta.gt.100..and.theta.le.800.)tscv=477.+0.491428*(theta-100.)
      if(theta.ge.800.)tscv=821.
      return
      end
c
c
      subroutine soutput
      implicit double precision (a-h,o-z)
      parameter(nmax=225,nemax=196,nbmax=60)
      dimension x(4),y(4)
      character*50 id,tpath,eppath,cctpath,coupath,pcase,matpath,nrun,
     .          nvid,pnvid,cname,epcase
      common/path/id,tpath,eppath,cctpath,coupath,pcase,matpath,nrun,
     .          nvid,pnvid,cname,epcase
      common/shp_/xcod(nmax),ycod(nmax),iel(nemax,4)
      common/geometry/nnode,nelem,time,dtime,beta,nbc,nbcq,nbct,ierr
      common/solid/su(2*nmax),du(2*nmax),psu(2*nmax)
      common/vol_/sfrac(nmax),ffrac(nmax),sdensity(nmax),fdensity(nmax)
      common/s_stress/ssigmxx(nemax,4),ssigmyy(nemax,4),
     .          ssigmxy(nemax,4),ssigmzz(nemax,4)
      common/s_strain/dstrnxx(nemax,4),dstrnyy(nemax,4),
     .          dstrnxy(nemax,4),dstrnzz(nemax,4),
     .          dstrnexx(nemax,4),dstrneyy(nemax,4),
     .          dstrnexy(nemax,4),dstrnezz(nemax,4),
     .          dstrnpxx(nemax,4),dstrnpyy(nemax,4),
     .          dstrnpxy(nemax,4),dstrnpzz(nemax,4),pwork(nemax,4)
      common/tstrain/tstrnexx(nemax,4),tstrneyy(nemax,4),
     .          tstrnexy(nemax,4),tstrnezz(nemax,4),
     .          tstrnpxx(nemax,4),tstrnpyy(nemax,4),
     .          tstrnpxy(nemax,4),tstrnpzz(nemax,4),
     .          tstrnxx(nemax,4),tstrnyy(nemax,4),
     .          tstrnxy(nemax,4),
     .          p_zone(nemax,4)
      write(10,*)'The current time is ',time
      write(10,*)'node #  dispx dispy'
      do 10 i=1,nnode
      write(10,101)i,du(2*i-1),du(2*i)
10    continue
101   format(i3,2(',',e10.4))
c print out then elemental value
      write(10,*)
     .' # strainxx  strainyy  strainxy  stressxx  stressyy  stressxy'
      if(eppath.eq.'thermoviscoplastic')then
      write(12,*)'The current time is ',time
      write(12,*)'#  dstrnexx  dstrtneyy  dstrnexy  dstrnezz ',
     .         '  dstrnpxx  dstrnpyy  dstrnpxy  dstrnpzz pwork'
      end if
      write(10,*)'in determining stress, the time is ',time
      do 20 ne=1,nelem
      x(1)=xcod(iel(ne,1))
      x(2)=xcod(iel(ne,2))
      x(3)=xcod(iel(ne,3))
      x(4)=xcod(iel(ne,4))
      y(1)=ycod(iel(ne,1))
      y(2)=ycod(iel(ne,2))
      y(3)=ycod(iel(ne,3))
      y(4)=ycod(iel(ne,4))
      fraction=(sfrac(iel(ne,1))+sfrac(iel(ne,2))+
     .          sfrac(iel(ne,3))+sfrac(iel(ne,4)))/4.
c strain component
      strnxx=velem(x,y,
     .  tstrnxx(ne,1),tstrnxx(ne,2),tstrnxx(ne,3),tstrnxx(ne,4))
      strnyy=velem(x,y,
     .  tstrnyy(ne,1),tstrnyy(ne,2),tstrnyy(ne,3),tstrnyy(ne,4))
      strnxy=velem(x,y,
     .  tstrnxy(ne,1),tstrnxy(ne,2),tstrnxy(ne,3),tstrnxy(ne,4))
c stress component
      strsxx=fraction*velem(x,y,
     .  ssigmxx(ne,1),ssigmxx(ne,2),ssigmxx(ne,3),ssigmxx(ne,4))
      strsyy=fraction*velem(x,y,
     .  ssigmyy(ne,1),ssigmyy(ne,2),ssigmyy(ne,3),ssigmyy(ne,4))
      strsxy=fraction*velem(x,y,
     .  ssigmxy(ne,1),ssigmxy(ne,2),ssigmxy(ne,3),ssigmxy(ne,4))
      strszz=fraction*velem(x,y,
     .  ssigmzz(ne,1),ssigmzz(ne,2),ssigmzz(ne,3),ssigmzz(ne,4))
      write(10,404)ne,strnxx,strnyy,strnxy,
     .          strsxx,strsyy,strsxy,strszz
c    write(10,404)ne,strsxx,strsyy,strszz
404   format(i3,7(',',e10.4))
c inelastic component
      if(eppath.eq.'thermoviscoplastic')then
c elastic component
      strnexx=fraction*velem(x,y,
     .  dstrnexx(ne,1),dstrnexx(ne,2),dstrnexx(ne,3),dstrnexx(ne,4))
      strneyy=fraction*velem(x,y,
     .  dstrneyy(ne,1),dstrneyy(ne,2),dstrneyy(ne,3),dstrneyy(ne,4))
      strnexy=fraction*velem(x,y,
     .  dstrnexy(ne,1),dstrnexy(ne,2),dstrnexy(ne,3),dstrnexy(ne,4))
      strnezz=fraction*velem(x,y,
     .  dstrnezz(ne,1),dstrnezz(ne,2),dstrnezz(ne,3),dstrnezz(ne,4))
c plastic component
      strnpxx=fraction*velem(x,y,
     .  dstrnpxx(ne,1),dstrnpxx(ne,2),dstrnpxx(ne,3),dstrnpxx(ne,4))
      strnpyy=fraction*velem(x,y,
     .  dstrnpyy(ne,1),dstrnpyy(ne,2),dstrnpyy(ne,3),dstrnpyy(ne,4))
      strnpxy=fraction*velem(x,y,
     .  dstrnpxy(ne,1),dstrnpxy(ne,2),dstrnpxy(ne,3),dstrnpxy(ne,4))
      strnpzz=fraction*velem(x,y,
     .  dstrnpzz(ne,1),dstrnpzz(ne,2),dstrnpzz(ne,3),dstrnpzz(ne,4))
c plastic zone
      plastic_zone=fraction*velem(x,y,
     .  p_zone(ne,1),p_zone(ne,2),p_zone(ne,3),p_zone(ne,4))
c plastic wrok term
      work=fraction*velem(x,y,
     .  pwork(ne,1),pwork(ne,2),pwork(ne,3),pwork(ne,4))
c    write(12,202)ne,strnexx,strneyy,strnexy,strnezz,
c   .          strnpxx,strnpyy,strnpxy,strnpzz,work,plastic_zone
      write(12,202)ne,work,plastic_zone
      end if
20    continue
202   format(i3,2(',',e10.4))
      return
      end
c
c
c
      subroutine foutput
      implicit double precision (a-h,o-z)
      parameter(nmax=225,nemax=196,nbmax=60)
      dimension x(4),y(4)
      common/shp_/xcod(nmax),ycod(nmax),iel(nemax,4)
      common/geometry/nnode,nelem,time,dtime,beta,nbc,nbcq,nbct,ierr
      common/fluid/fv(2*nmax),cfk(2*nmax),pfk(2*nmax)
      common/f_stress/fsigmxx(nemax,4),fsigmyy(nemax,4),
     .          fsigmxy(nemax,4),fsigmzz(nemax,4)
      common/f_strain/fstrnxx(nemax,4),fstrnyy(nemax,4),
     .          fstrnxy(nemax,4),fstrnzz(nemax,4)
      write(11,*)'The current time is ',time
      write(11,*)'node #  velocity_x  velocity_y'
      k=0
c   do 10 i=1,211,15
c   do 20 j=0,8
c   ij=i+j
c   k=k+1
c   write(11,101)k,fv(2*ij-1),fv(2*ij)
c 20  continue
c 10  continue
      do 10 i=1,nnode
      write(11,101)i,fv(2*i-1),fv(2*i)
10    continue
c print out then elemental value
101   format(i3,2(',',e10.4))
      write(11,*)
     .' # strainxx  strainyy  strainxy  stressxx  stressyy  stressxy',
     .' pressure'
      do 30 ne=1,nelem
      x(1)=xcod(iel(ne,1))
      x(2)=xcod(iel(ne,2))
      x(3)=xcod(iel(ne,3))
      x(4)=xcod(iel(ne,4))
      y(1)=ycod(iel(ne,1))
      y(2)=ycod(iel(ne,2))
      y(3)=ycod(iel(ne,3))
      y(4)=ycod(iel(ne,4))
      fraction=1.
c strain component
      strnxx=fraction*velem(x,y,
     .  fstrnxx(ne,1),fstrnxx(ne,2),fstrnxx(ne,3),fstrnxx(ne,4))
      strnyy=fraction*velem(x,y,
     .  fstrnyy(ne,1),fstrnyy(ne,2),fstrnyy(ne,3),fstrnyy(ne,4))
      strnxy=fraction*velem(x,y,
     .  fstrnxy(ne,1),fstrnxy(ne,2),fstrnxy(ne,3),fstrnxy(ne,4))
c stress component
      strsxx=fraction*velem(x,y,
     .  fsigmxx(ne,1),fsigmxx(ne,2),fsigmxx(ne,3),fsigmxx(ne,4))
      strsyy=fraction*velem(x,y,
     .  fsigmyy(ne,1),fsigmyy(ne,2),fsigmyy(ne,3),fsigmyy(ne,4))
      strsxy=fraction*velem(x,y,
     .  fsigmxy(ne,1),fsigmxy(ne,2),fsigmxy(ne,3),fsigmxy(ne,4))
      p=-(strsxx+strsyy)/2.
c    write(11,404)ne,strnxx,strnyy,strnxy,strsxx,strsyy,strsxy,p
30    continue
c 404  format(i3,7(',',e10.4))
      return
      end
c
c
c
      function velem(x,y,vint1,vint2,vint3,vint4)
      implicit double precision (a-h,o-z)
      dimension vint(4),x(4),y(4),xi(2),eta(2),
     .          derin(2,4),vjn(2,2)
      data xi   / -0.57735026,0.57735026/
      data eta  / -0.57735026,0.57735026/
      vint(1)=vint1
      vint(2)=vint2
      vint(3)=vint3
      vint(4)=vint4
c reset the volume dv
      dvolume=0.
c reset the value
      velem=0.
c for every single element
      do 20 k=1,4
c define the order of the point
      if(k.eq.1)then
      ixi =1
      ieta=1
      end if
      if(k.eq.2)then
      ixi =2
      ieta=1
      end if
      if(k.eq.3)then
      ixi =2
      ieta=2
      end if
      if(k.eq.4)then
      ixi =1
      ieta=2
      end if
c the derivatives using usual shape functions
      derin(1,1)=-(1.-eta(ieta))/4.
      derin(1,2)= (1.-eta(ieta))/4.
      derin(1,3)= (1.+eta(ieta))/4.
      derin(1,4)=-(1.+eta(ieta))/4.
c
      derin(2,1)=-(1.-xi(ixi))/4.
      derin(2,2)=-(1.+xi(ixi))/4.
      derin(2,3)= (1.+xi(ixi))/4.
      derin(2,4)= (1.-xi(ixi))/4.
c initilize the jacobian matrix
      do 50 i=1,2
      do 60 j=1,2
      vjn(i,j)=0.
60    continue
50    continue
c define jacobian components
      do 100 nn=1,4
c jacobian of usual shape functions
      vjn(1,1)=vjn(1,1)+derin(1,nn)*x(nn)
      vjn(1,2)=vjn(1,2)+derin(1,nn)*y(nn)
      vjn(2,1)=vjn(2,1)+derin(2,nn)*x(nn)
      vjn(2,2)=vjn(2,2)+derin(2,nn)*y(nn)
100   continue
c calculate the jacobian $ bold j$
      vjacon=vjn(1,1)*vjn(2,2)-vjn(1,2)*vjn(2,1)
      dvolume=dvolume+vjacon
      velem=velem+vint(k)*vjacon
20    continue
c divided by volume dv
      velem=velem/dvolume
      return
      end
c
c
      subroutine dump
      implicit double precision (a-h,o-z)
      parameter(nmax=225,nemax=196,nbmax=60)
      character*40 sbc(2*nmax)
      character*40 fbc(2*nmax)
      character*50 id,tpath,eppath,cctpath,coupath,pcase,matpath,nrun,
     .          nvid,pnvid,cname,epcase
      character*4 bcq(nbmax)
      common/path/id,tpath,eppath,cctpath,coupath,pcase,matpath,nrun,
     .          nvid,pnvid,cname,epcase
      common/geometry/nnode,nelem,time,dtime,beta,nbc,nbcq,nbct,ierr
      common/shp_/xcod(nmax),ycod(nmax),iel(nemax,4)
      common/temperature/theta(nmax),gtheta(nmax),ptheta(nmax),
     .          dtheta(nmax),ptk3(nmax),tk3(nmax)
      common/t_boundary/bcq,itbd(nbmax,2),valueq(nbmax,2),ielt(nbmax),
     .          valuet(nbmax)
      common/s_boundary/sbc,svalue(2*nmax)
      common/f_boundary/fbc,fvalue(2*nmax)
      common/phs_/strnph(nmax),pstrnph(nmax),dstrnph(nmax),dvf(nmax),
     .          va(nmax),vb(nmax),vf(nmax),vp(nmax),vm(nmax),tmax(nmax)
      common/solid/su(2*nmax),du(2*nmax),psu(2*nmax)
      common/fluid/fv(2*nmax),cfk(2*nmax),pfk(2*nmax)
      common/s_stress/ssigmxx(nemax,4),ssigmyy(nemax,4),
     .          ssigmxy(nemax,4),ssigmzz(nemax,4)
      common/s_strain/dstrnxx(nemax,4),dstrnyy(nemax,4),
     .          dstrnxy(nemax,4),dstrnzz(nemax,4),
     .          dstrnexx(nemax,4),dstrneyy(nemax,4),
     .          dstrnexy(nemax,4),dstrnezz(nemax,4),
     .          dstrnpxx(nemax,4),dstrnpyy(nemax,4),
     .          dstrnpxy(nemax,4),dstrnpzz(nemax,4),pwork(nemax,4)
      common/tstrain/tstrnexx(nemax,4),tstrneyy(nemax,4),
     .          tstrnexy(nemax,4),tstrnezz(nemax,4),
     .          tstrnpxx(nemax,4),tstrnpyy(nemax,4),
     .          tstrnpxy(nemax,4),tstrnpzz(nemax,4),
     .          tstrnxx(nemax,4),tstrnyy(nemax,4),
     .          tstrnxy(nemax,4),
     .          p_zone(nemax,4)
      common/f_stress/fsigmxx(nemax,4),fsigmyy(nemax,4),
     .          fsigmxy(nemax,4),fsigmzz(nemax,4)
      common/f_strain/fstrnxx(nemax,4),fstrnyy(nemax,4),
     .          fstrnxy(nemax,4),fstrnzz(nemax,4)
      common/back/omegaxx(nemax,4),omegayy(nemax,4),
     .          omegaxy(nemax,4),omegazz(nemax,4)
c
      common/dmp_/begin,end
      open(21,file='fem2.dump',form='unformatted')
      write(21)id,tpath,eppath,cctpath,coupath,pcase,matpath,nrun,
     .        nvid,pnvid,cname,epcase
      write(21)nnode,nelem,time,dtime,nbc,nbcq,nbct
      write(21)xcod,ycod,iel
      write(21)theta,gtheta,ptheta,dtheta,ptk3
      write(21)bcq,itbd,ielt,valuet
      write(21)strnph,pstrnph,dstrnph,dvf,va,vb,vf,vp,vm,tmax
      write(21)sbc,svalue,fbc,fvalue
      write(21)du,psu
      write(21)fv,cfk,pfk
      write(21)ssigmxx,ssigmyy,ssigmxy,ssigmzz
      write(21)dstrnxx,dstrnyy,dstrnxy,dstrnzz,
     .        dstrnexx,dstrneyy,dstrnexy,dstrnezz,
     .        dstrnpxx,dstrnpyy,dstrnpxy,dstrnpzz,pwork
      write(21)tstrnexx,tstrneyy,tstrnexy,tstrnezz,
     .        tstrnpxx,tstrnpyy,tstrnpxy,tstrnpzz,
     .        tstrnxx,tstrnyy,tstrnxy
      write(21)fsigmxx,fsigmyy,fsigmxy,fsigmzz
      write(21)fstrnxx,fstrnyy,fstrnxy,fstrnzz
      write(21)omegaxx,omegayy,omegaxy,omegazz
      close (21)
      stop
      end
c
c
      subroutine chcek(cid,nstatus,niterate)
      implicit double precision (a-h,o-z)
      parameter(nmax=225,nemax=196,nbmax=60)
      character*50 id,tpath,eppath,cctpath,coupath,pcase,matpath,nrun,
     .        nvid,pnvid,cname,epcase
      character*20 cid,nstatus
      common/geometry/nnode,nelem,time,dtime,beta,nbc,nbcq,nbct,ierr
      common/temperature/theta(nmax),gtheta(nmax),ptheta(nmax),
     .        dtheta(nmax),ptk3(nmax),tk3(nmax)
      error0=1.e-04
c!RESTORED (A2): compare new iterate gtheta with previous iterate theta, then update theta
      error=abs((gtheta(1)-theta(1))/theta(1))
      do 10 i=2,nnode
      error=dmax1(error,abs((gtheta(i)-theta(i))/theta(i)))
10    continue
c!S2: under-relaxation (omega) of the temperature iterate; without it the
c!    melting/latent-heat fixed-point iteration oscillates solid<->fluid forever
      omega=0.5d0
      do 20 i=1,nnode
      theta(i)=theta(i)+omega*(gtheta(i)-theta(i))
20    continue
      if(error.gt.error0)nstatus='diverge'
      if(error.le.error0)nstatus='converge'
      niterate=niterate+1
      return
      end
