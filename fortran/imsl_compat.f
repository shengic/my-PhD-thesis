c imsl_compat.f  v0.1  2026-12-20
c Minimal replacements for the IMSL / system routines used by weld.f,
c with the exact argument lists of the original calls.
c   dl2lrg(n,a,lda,b,ipath,x,fac,ipvt,wk)  general real system, LU (LAPACK dgetrf/dgetrs)
c   dl2lsf(n,a,lda,b,x,fac,ipvt,wk)        symmetric real system (solved with the same LU)
c   dlslsf(n,a,lda,b,x)                    small symmetric system, no user workspace
c   divprk(ido,n,fcn,t,tend,tol,param,y)   IVP solver; adaptive RK45 (Dormand-Prince)
c                                           ido=1/2 integrate t->tend, ido=3 release (no-op)
c   cputime(dummy)                         CPU seconds (double precision function)
c   imod(i,j)                              integer mod
c A is never overwritten (as in IMSL): it is copied into FAC first.
c
      subroutine dl2lrg(n,a,lda,b,ipath,x,fac,ipvt,wk)
      implicit double precision (a-h,o-z)
      dimension a(lda,*),b(*),x(*),fac(lda,*),ipvt(*),wk(*)
      integer ipvt
      character*1 trans
      do 10 j=1,n
      do 10 i=1,n
      fac(i,j)=a(i,j)
10    continue
      do 20 i=1,n
      x(i)=b(i)
20    continue
      call dgetrf(n,n,fac,lda,ipvt,info)
      if(info.ne.0)then
         print*,'dl2lrg: singular matrix, dgetrf info=',info
         stop 'dl2lrg'
      end if
      trans='N'
      if(ipath.eq.2)trans='T'
      call dgetrs(trans,n,1,fac,lda,ipvt,x,n,info)
      return
      end
c
      subroutine dl2lsf(n,a,lda,b,x,fac,ipvt,wk)
      implicit double precision (a-h,o-z)
      dimension a(lda,*),b(*),x(*),fac(lda,*),ipvt(*),wk(*)
      integer ipvt
      call dl2lrg(n,a,lda,b,1,x,fac,ipvt,wk)
      return
      end
c
      subroutine dlslsf(n,a,lda,b,x)
      implicit double precision (a-h,o-z)
      dimension a(lda,*),b(*),x(*)
      parameter(nmx=10)
      dimension fac(nmx,nmx),wk(nmx)
      integer ipvt(nmx)
      if(n.gt.nmx)stop 'dlslsf: n too large'
      do 10 j=1,n
      do 10 i=1,n
      fac(i,j)=a(i,j)
10    continue
      do 20 i=1,n
      x(i)=b(i)
20    continue
      call dgetrf(n,n,fac,nmx,ipvt,info)
      if(info.ne.0)then
         print*,'dlslsf: singular matrix, info=',info
         stop 'dlslsf'
      end if
      call dgetrs('N',n,1,fac,nmx,ipvt,x,n,info)
      return
      end
c
      subroutine divprk(ido,n,fcn,t,tend,tol,param,y)
c adaptive Dormand-Prince RK5(4) with step-size control; mixed abs/rel error = tol
      implicit double precision (a-h,o-z)
      parameter(nmx=20)
      dimension y(*),param(*)
      dimension k1(nmx),k2(nmx),k3(nmx),k4(nmx),k5(nmx),k6(nmx),k7(nmx),
     .          yt(nmx),y5(nmx),y4(nmx)
      double precision k1,k2,k3,k4,k5,k6,k7
      external fcn
      if(ido.eq.3)return
      if(n.gt.nmx)stop 'divprk: n too large'
      if(tend.le.t)return
      h=(tend-t)
      hmin=(tend-t)*1.d-12
      nstep=0
100   continue
      if(t+h.gt.tend)h=tend-t
      call fcn(n,t,y,k1)
      do 1 i=1,n
1     yt(i)=y(i)+h*(k1(i)/5.d0)
      call fcn(n,t+h/5.d0,yt,k2)
      do 2 i=1,n
2     yt(i)=y(i)+h*(3.d0/40.d0*k1(i)+9.d0/40.d0*k2(i))
      call fcn(n,t+3.d0*h/10.d0,yt,k3)
      do 3 i=1,n
3     yt(i)=y(i)+h*(44.d0/45.d0*k1(i)-56.d0/15.d0*k2(i)+32.d0/9.d0*k3(i))
      call fcn(n,t+4.d0*h/5.d0,yt,k4)
      do 4 i=1,n
4     yt(i)=y(i)+h*(19372.d0/6561.d0*k1(i)-25360.d0/2187.d0*k2(i)
     .      +64448.d0/6561.d0*k3(i)-212.d0/729.d0*k4(i))
      call fcn(n,t+8.d0*h/9.d0,yt,k5)
      do 5 i=1,n
5     yt(i)=y(i)+h*(9017.d0/3168.d0*k1(i)-355.d0/33.d0*k2(i)
     .      +46732.d0/5247.d0*k3(i)+49.d0/176.d0*k4(i)
     .      -5103.d0/18656.d0*k5(i))
      call fcn(n,t+h,yt,k6)
      do 6 i=1,n
6     y5(i)=y(i)+h*(35.d0/384.d0*k1(i)+500.d0/1113.d0*k3(i)
     .      +125.d0/192.d0*k4(i)-2187.d0/6784.d0*k5(i)+11.d0/84.d0*k6(i))
      call fcn(n,t+h,y5,k7)
      do 7 i=1,n
7     y4(i)=y(i)+h*(5179.d0/57600.d0*k1(i)+7571.d0/16695.d0*k3(i)
     .      +393.d0/640.d0*k4(i)-92097.d0/339200.d0*k5(i)
     .      +187.d0/2100.d0*k6(i)+1.d0/40.d0*k7(i))
      err=0.d0
      do 8 i=1,n
      sc=tol*(1.d0+max(abs(y(i)),abs(y5(i))))
      err=max(err,abs(y5(i)-y4(i))/sc)
8     continue
      if(err.le.1.d0.or.h.le.hmin)then
         t=t+h
         do 9 i=1,n
9        y(i)=y5(i)
         nstep=nstep+1
      end if
      if(err.gt.1.d-10)then
         fac=0.9d0*err**(-0.2d0)
      else
         fac=5.d0
      end if
      fac=min(5.d0,max(0.2d0,fac))
      h=max(h*fac,hmin)
      if(t.lt.tend.and.nstep.lt.1000000)go to 100
      ido=2
      return
      end
c
      double precision function cputime(dummy)
c elapsed seconds via system_clock (vDSO, cheap). cpu_time()/getrusage is a real
c syscall and dominated the run time: unified calls cputime at every sub-step reset.
      integer*8 ic,ir
      call system_clock(ic,ir)
      cputime=dble(ic)/dble(ir)
      return
      end
c
      integer function imod(i,j)
      integer i,j
      imod=mod(i,j)
      return
      end
