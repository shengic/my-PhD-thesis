<<<PAGE 221>>>
3301    end
3302 
3303 
3304 
3305    subroutine bodner(cpwork,ppwork)
3306    implicit double precision (a-h,o-z)
3307    dimension devit(4)
3308    common/bconst/d0,z0,z1,m0,m1,n,al
3309    common/new_guess/guessvp(4),dstrainp(4),csigma(4),
3310   .          cdevit(4),dt,omega(4),pomega(4)
3311    real*8 m1,m0,n
3312    do 10 i=1,4
3313    devit(i)=cdevit(i)
3314 10  continue
3315    effstrs=sqrt(1.5*(
3316   .devit(1)*devit(1)+devit(2)*devit(2)+devit(4)*devit(4)+
3317   .2.*devit(3)*devit(3)))
3318calculate the parameter vm to avoid overflow
3319    if(abs(al*cpwork).gt.1.e04)vm=m0
3320    if(abs(al*cpwork).lt.1.e-20)vm=m0+m1
3321    if(abs(al*cpwork).le.1.e04.and.abs(al*cpwork).ge.1.e-20)
3322   .vm=m0+m1*exp(-al*cpwork)
3323calculate the parameter cz to avoid overflow
3324   print*,'vm*cpwork',vm*cpwork
3325    if(abs(vm*cpwork).gt.1.e04)cz=z1
3326    if(abs(vm*cpwork).lt.1.e-20)cz=z0
3327    if(abs(vm*cpwork).le.1.e04.and.abs(vm*cpwork).ge.1.e-20)
3328   .cz=z1-(z1-z0)*exp(-vm*cpwork)
3329c aoid the limit value when effective stresses tend to zero
3330    if(effstrs.le.1.e-30.or.((cz/effstrs)**(2*n)*0.5).ge.1.e06)then
3331    do 20 i=1,4
3332    dstrainp(i)=0.
3333 20  continue
3334    else
3335 
3336calculate the incremental plastic strains by Bodner-Partom equation
3337    dcoeff=dt*sqrt(3.)*d0*dexp(-(cz/effstrs)**(2*n)*0.5)/effstrs
3338    do 30 i=1,4
3339    dstrainp(i)=dcoeff*devit(i)
3340 30  continue
3341 
3342    end if
3343c accumulating the plastic work
3344    cpwork=ppwork+(csigma(1)*dstrainp(1))+
3345   .          (csigma(2)*dstrainp(2))+2.*
3346   .          (csigma(3)*dstrainp(3))+
3347   .          (csigma(4)*dstrainp(4))
3348    if(cpwork.gt.2000.)cpwork=2000.
3349    return
3350    end
<<<PAGE 222>>>
3351
3352
3353    subroutine walker
3354    parameter(neq=4)
3355    implicit double precision (a-h,o-z)
3356    dimension param(50),y(4),devit(4)
3357    external bstress,divprk
3358    real*8 n2,n3,n4,n5,n6,n7,d1,d2,beta
3359    common/wconst/n2,n3,n4,n5,n6,n7,d1,d2,beta,r0
3360    common/new_guess/guessvp(4),dstrainp(4),csigma(4),
3361   .          cdevit(4),dt,omega(4),pomega(4)
3362
3363c set the initial value of backstress
3364    do 5 i=1,4
3365    y(i)=pomega(i)
3366 5  continue
3367    ido=1
3368    error=1.e-04
3369    param(10)=1.
3370    t=0.
3371c determine back stress omega_ij
3372    call divprk(ido,neq,bstress,t,dt,error,param,y)
3373    do 10 i=1,4
3374    omega(i)=y(i)
3375c determine the net deviator stress
3376c this devit is not real devit in the main program
3377    devit(i)=1.5*cdevit(i)-omega(i)
3378 10  continue
3379    ido=3
3380    call divprk(ido,neq,bstress,t,dt,error,param,y)
3381c determine the dummy effective stress of s_ij prime (2./3.) is correct
3382    effstrs=sqrt(0.6666666666*(
3383   .    devit(1)*devit(1)+devit(2)*devit(2)+devit(4)*devit(4)+
3384   . 2.*devit(3)*devit(3)))
3385c determine the effective plastic strain increment
3386    gefstrnp=sqrt(0.6666666666*(
3387   .    guessvp(1)*guessvp(1)+guessvp(2)*guessvp(2)+
3388   .    guessvp(4)*guessvp(4)+
3389   . 2.*guessvp(3)*guessvp(3)))
3390c determine the hardening papameter
3391    d=d1-d2*exp(-n7*gefstrnp)
3392c calculate the ratio between epvp = c devit
3393    if((effstrs/d).ge.100.)then
3394    dcoeff=1.e-20
3395    else
3396    dcoeff=dt*(exp(effstrs/d)-1.)/(beta*effstrs)
3397    end if
3398c aoid the limit value when effective stresses tend to zero
3399    if(effstrs.le.1.e-30)then
3400    do 30 i=1,4
<<<PAGE 223>>>
3401    dstrainp(i)=0.
3402 30  continue
3403    else
3404c********************************************************
3405c calculate the incremental plastic strains by Walker equation
3406    do 40 i=1,4
3407    dstrainp(i)=dcoeff*devit(i)
3408 40  continue
3409c********************************************************
3410    end if
3411    return
3412    end
3413
3414
3415    subroutine bstress(neq,t,y,yprime)
3416    implicit double precision (a-h,o-z)
3417    dimension y(neq),yprime(neq)
3418    common/wconst/n2,n3,n4,n5,n6,n7,d1,d2,beta,r0
3419    common/new_guess/guessvp(4),dstrainp(4),csigma(4),
3420   .          cdevit(4),dt,omega(4),pomega(4)
3421    real*8 n2,n3,n4,n5,n6,n7,d1,d2,beta
3422c determine the coefficient for back stress omega_ij
3423    gefstrnp=sqrt(0.6666666666*(
3424   .    guessvp(1)*guessvp(1)+guessvp(2)*guessvp(2)+
3425   .    guessvp(4)*guessvp(4)+
3426   . 2.*guessvp(3)*guessvp(3)))
3427    rdot=gefstrnp/dt
3428    if(rdot.le.1.e-20)then
3429    gamma=n6
3430    else
3431    gamma=(n3+n4*exp(-n5*abs(log(rdot/r0))))*rdot+n6
3432    end if
3433    do 10 i=1,4
3434    yprime(i)=n2*guessvp(i)/dt-y(i)*gamma
3435 10  continue
3436    return
3437    end
3438
3439
3440    subroutine walker2
3441    parameter(neq=4)
3442    implicit double precision (a-h,o-z)
3443    dimension param(50),y(4),devit(4)
3444    external bstress,divprk
3445    real*8 n2,n3,n4,n5,n6,n7,d1,d2,beta
3446    common/wconst/n2,n3,n4,n5,n6,n7,d1,d2,beta,r0
3447    common/new_guess/guessvp(4),dstrainp(4),csigma(4),
3448   .          cdevit(4),dt,omega(4),pomega(4)
3449c set the initial value of backstress
3450c determine the coefficient for back stress omega_ij
<<<PAGE 224>>>
3451    gefstrnp=sqrt(0.6666666666*(
3452   .    guessvp(1)*guessvp(1)+
3453   .    guessvp(2)*guessvp(2)+guessvp(4)*guessvp(4)+
3454   . 2.*guessvp(3)*guessvp(3)))
3455    rdot=gefstrnp/dt
3456    if(rdot.le.1.e-20)then
3457    const2=n6
3458    else
3459    const2=(n3+n4*exp(-n5*abs(log(rdot/r0))))*rdot+n6
3460    end if
3461    do 10 i=1,4
3462    const1=n2*guessvp(i)/dt
3463    omega(i)=const1/const2+exp(-const2*dt)*(pomega(i)-const1/const2)
3464c determine the net deviator stress
3465c this devit is not real devit in the main program
3466    devit(i)=1.5*cdevit(i)-omega(i)
3467 10  continue
3468c determine the dummy effective stress of s_ij prime (2./3.) is correct
3469    effstrs=sqrt(0.6666666666*(
3470   .    devit(1)*devit(1)+devit(2)*devit(2)+devit(4)*devit(4)+
3471   . 2.*devit(3)*devit(3)))
3472c determine the effective plastic strain increment
3473    gefstrnp=sqrt(0.6666666666*(
3474   .    guessvp(1)*guessvp(1)+guessvp(2)*guessvp(2)+
3475   .    guessvp(4)*guessvp(4)+2.*guessvp(3)*guessvp(3)))
3476c determine the hardening papameter
3477    d=d1-d2*exp(-n7*gefstrnp)
3478c calculate the ratio between epvp = c devit
3479    if((effstrs/d).ge.100.)then
3480    dcoeff=1.e-20
3481    else
3482    dcoeff=dt*(exp(effstrs/d)-1.)/(beta*effstrs)
3483    end if
3484c aoid the limit value when effective stresses tend to zero
3485    if(effstrs.le.1.e-30)then
3486    do 30 i=1,4
3487    dstrainp(i)=0.
3488 30  continue
3489    else
3490c********************************************************
3491c calculate the incremental plastic strains by Walker equation
3492    do 40 i=1,4
3493    dstrainp(i)=dcoeff*devit(i)
3494 40  continue
3495c********************************************************
3496    end if
3497    return
3498    end
3499
3500
<<<PAGE 225>>>
3501
3502    subroutine cwalker(theta)
3503    implicit double precision (a-z)
3504    character*10 dummy
3505    real*8 n2,n3,n4,n5,n6,n7,d1,d2,beta
3506    common/wconst/n2,n3,n4,n5,n6,n7,d1,d2,beta,r0
3507    data
3508   .n2,    n3, n4, n5, n6,    n7, d1, d2, beta,r0/
3509   .2.41e06,2000.,0.,0.3117, 4.83e-02,0.,12.4,0.,1.73e21,1.e-04/
3510c from paper
3511c   .2.274e5,750,-250.,.6600,2.5e-4,18.0,4.823,2.067,
3512c   .1.d40,3.05e-05/
3513    return
3514    end
3515
3516
3517    subroutine cbodner(theta0)
3518    implicit double precision (a-h,o-z)
3519    character*50 id,tpath,eppath,cctpath,coupath,pcase,matpath,nrun,
3520   .          nvid,pnvid,cname,epcase
3521    common/path/id,tpath,eppath,cctpath,coupath,pcase,matpath,nrun,
3522   .          nvid,pnvid,cname,epcase
3523    common/sconst/emode(3,3),rmu,rlambda,e,poisson,bulk,expcof
3524    common/bconst/d0,z0,z1,m0,m1,n,al
3525    common/t/ne,inode,stemp,ftemp
3526    real*8 m1,m0,n
3527    theta=theta0-273.
3528    stemp0=stemp
3529    d0=10000.
3530    n=3.2
3531    m0=0.15
3532    m1=0.25
3533    al=0.0034
3534    z0=2700.
3535    z1=3000.
3536    if(theta.ge.stemp0.and.theta.lt.ftemp)then
3537    d0= 10000.+(10000.-1000.)/(stemp0-ftemp)*(theta-stemp0)
3538    end if
3539    if(theta.gt.ftemp)then
3540    d0=1000.
3541    end if
3542c power n
3543    if(theta.le.863.4)then
3544    n=1.055
3545    else
3546    n=-1.0524+2394.74/theta
3547    end if
3548c z0 parameter
3549    if(theta.le.838)then
3550    z0=2700.
<<<PAGE 226>>>
3551    else
3552    z0=-4950+8.5E6/theta
3553    end if
3554    return
3555    end
3556
3557
3558    function ssign(x)
3559    implicit double precision(a-h,o-z)
3560    if(x.gt.0.)ssign=1.
3561    if(abs(x).le.1.e-50)ssign=0.
3562    if(x.lt.0.)ssign=-1.
3563    return
3564    end
3565
3566
3567c subroutine for nodal strain, stress in fluid phase
3568    subroutine freform
3569    implicit double precision (a-h,o-z)
3570    parameter(nmax=225,nemax=196,nbmax=60)
3571    common/geometry/nnode,nelem,time,dtime,beta,nbc,nbcq,nbct,ierr
3572    common/shape/xcod(nmax),ycod(nmax),iel(nemax,4)
3573    common/temperature/theta(nmax),gtheta(nmax),ptheta(nmax),
3574   .          dtheta(nmax),ptk3(nmax),tk3(nmax)
3575    common/volume/sfrac(nmax),ffrac(nmax),sdensity(nmax),fdensity(nmax)
3576    common/fluid/fv(2*nmax),cfk(2*nmax),pfk(2*nmax)
3577    common/fconst/fmode(3,3),viscos,dlambda
3578    common/f_stress/fsigmxx(nemax,4),fsigmyy(nemax,4),
3579   .          fsigmxy(nemax,4),fsigmzz(nemax,4)
3580    common/f_strain/fstrnxx(nemax,4),fstrnyy(nemax,4),
3581   .          fstrnxy(nemax,4),fstrnzz(nemax,4)
3582c re-exam the fluid
3583c   do 10 i=1,nnode
3584c   if(ffrac(i).le.1.e-05)then
3585c   fv(2*i-1)=0.
3586c   fv(2*i  )=0.
3587c   end if
3588c 10  continue
3589c calculate the incremental total strains for every element
3590    do 40 ne=1,nelem
3591c calculating the parameters for every integrating point
3592    do 50 inode=1,4
3593c interpolating the fluid volume fraction
3594    fraction=shape(inode,xcod(iel(ne,1)),ycod(iel(ne,1)),
3595   .          xcod(iel(ne,2)),ycod(iel(ne,2)),
3596   .          xcod(iel(ne,3)),ycod(iel(ne,3)),
3597   .          xcod(iel(ne,4)),ycod(iel(ne,4)),
3598   .          ffrac(iel(ne,1)),ffrac(iel(ne,2)),
3599   .          ffrac(iel(ne,3)),ffrac(iel(ne,4)))
3600c evaluate the incremental total strains on the integrating points
<<<PAGE 227>>>
3601c everytime determine one point
3602c 4*ne-3 = xx component
3603c 4*ne-2 = yy component
3604c 4*ne-1 = xy component
3605c 4*ne   = zz component
3606c ordering the number of the component
3607c inode=four node no.
3608c
3609c   4-----3
3610c   |     |
3611c   |     |
3612c   1-----2
3613c
3614    call evalue(inode,xcod(iel(ne,1)),ycod(iel(ne,1)),
3615   .               xcod(iel(ne,2)),ycod(iel(ne,2)),
3616   .               xcod(iel(ne,3)),ycod(iel(ne,3)),
3617   .               xcod(iel(ne,4)),ycod(iel(ne,4)),
3618   .          fv(2*iel(ne,1)-1),fv(2*iel(ne,1)),
3619   .          fv(2*iel(ne,2)-1),fv(2*iel(ne,2)),
3620   .          fv(2*iel(ne,3)-1),fv(2*iel(ne,3)),
3621   .          fv(2*iel(ne,4)-1),fv(2*iel(ne,4)),
3622   .          fstrnxx(ne,inode),fstrnyy(ne,inode),
3623   .          fstrnxy(ne,inode))
3624c determine the pressure
3625    if(inode.eq.1)
3626   .call pevalue(inode,xcod(iel(ne,1)),ycod(iel(ne,1)),
3627   .               xcod(iel(ne,2)),ycod(iel(ne,2)),
3628   .               xcod(iel(ne,3)),ycod(iel(ne,3)),
3629   .               xcod(iel(ne,4)),ycod(iel(ne,4)),
3630   .          fv(2*iel(ne,1)-1),fv(2*iel(ne,1)),
3631   .          fv(2*iel(ne,2)-1),fv(2*iel(ne,2)),
3632   .          fv(2*iel(ne,3)-1),fv(2*iel(ne,3)),
3633   .          fv(2*iel(ne,4)-1),fv(2*iel(ne,4)),
3634   .          p)
3635c     p=-dlambda*(fstrnxx(ne,inode)+fstrnyy(ne,inode))
3636c calculating the temperature on the integrating point
3637    thetaint=shape(inode,xcod(iel(ne,1)),ycod(iel(ne,1)),
3638   .               xcod(iel(ne,2)),ycod(iel(ne,2)),
3639   .               xcod(iel(ne,3)),ycod(iel(ne,3)),
3640   .               xcod(iel(ne,4)),ycod(iel(ne,4)),
3641   .               theta(iel(ne,1)),theta(iel(ne,2)),
3642   .               theta(iel(ne,3)),theta(iel(ne,4)))
3643    call fmodulus(thetaint)
3644    fsigmxx(ne,inode)=2.*viscos*fstrnxx(ne,inode)-p
3645    fsigmyy(ne,inode)=2.*viscos*fstrnyy(ne,inode)-p
3646    fsigmxy(ne,inode)=2.*viscos*fstrnxy(ne,inode)
3647 50  continue
3648 40  continue
3649    return
3650    end
<<<PAGE 228>>>
3651
3652
3653    subroutine evalue(k,x1,y1,x2,y2,x3,y3,x4,y4,
3654   .               u1,v1,u2,v2,u3,v3,u4,v4,
3655   .               strainxx,strainyy,
3656   .               strainxy)
3657    implicit double precision (a-h,o-z)
3658    dimension xi(2),eta(2),x(4),y(4),u(8),bn(3,8),
3659   .          derin(2,4),vjn(2,2)
3660    data xi   / -0.57735026,0.57735026/
3661    data eta  / -0.57735026,0.57735026/
3662    x(1)=x1
3663    y(1)=y1
3664    x(2)=x2
3665    y(2)=y2
3666    x(3)=x3
3667    y(3)=y3
3668    x(4)=x4
3669    y(4)=y4
3670    u(1)=u1
3671    u(2)=v1
3672    u(3)=u2
3673    u(4)=v2
3674    u(5)=u3
3675    u(6)=v3
3676    u(7)=u4
3677    u(8)=v4
3678    strainxx=0.
3679    strainyy=0.
3680    strainxy=0.
3681    strainzz=0
3682c define the order of the point
3683    if(k.eq.1)then
3684    ixi =1
3685    ieta=1
3686    end if
3687    if(k.eq.2)then
3688    ixi =2
3689    ieta=1
3690    end if
3691    if(k.eq.3)then
3692    ixi =2
3693    ieta=2
3694    end if
3695    if(k.eq.4)then
3696    ixi =1
3697    ieta=2
3698    end if
3699c the derivatives using usual shape functions
3700    derin(1,1)=-(1.-eta(ieta))/4.
<<<PAGE 229>>>
3701    derin(1,2)= (1.-eta(ieta))/4.
3702    derin(1,3)= (1.+eta(ieta))/4.
3703    derin(1,4)=-(1.+eta(ieta))/4.
3704
3705    derin(2,1)=-(1.-xi(ixi))/4.
3706    derin(2,2)=-(1.+xi(ixi))/4.
3707    derin(2,3)= (1.+xi(ixi))/4.
3708    derin(2,4)= (1.-xi(ixi))/4.
3709c initilize the jacobian matrix
3710    do 50 i=1,2
3711    do 60 j=1,2
3712    vjn(i,j)=0.
371360  continue
371450  continue
3715c define jacobian components
3716    do 100 nn=1,4
3717c jacobian of usual shape functions
3718    vjn(1,1)=vjn(1,1)+derin(1,nn)*x(nn)
3719    vjn(1,2)=vjn(1,2)+derin(1,nn)*y(nn)
3720    vjn(2,1)=vjn(2,1)+derin(2,nn)*x(nn)
3721    vjn(2,2)=vjn(2,2)+derin(2,nn)*y(nn)
3722100  continue
3723c calculate the jacobian $ bold j$
3724    vjacon=vjn(1,1)*vjn(2,2)-vjn(1,2)*vjn(2,1)
3725c calculate the b matrix components $bold b$ using usual shape functions
3726c for xx component only
3727    bn(1,1)=(derin(1,1)*vjn(2,2)-derin(2,1)*vjn(1,2))/vjacon
3728    bn(1,2)=0.
3729    bn(1,3)=(derin(1,2)*vjn(2,2)-derin(2,2)*vjn(1,2))/vjacon
3730    bn(1,4)=0.
3731    bn(1,5)=(derin(1,3)*vjn(2,2)-derin(2,3)*vjn(1,2))/vjacon
3732    bn(1,6)=0.
3733    bn(1,7)=(derin(1,4)*vjn(2,2)-derin(2,4)*vjn(1,2))/vjacon
3734    bn(1,8)=0.
3735c for yy component only
3736    bn(2,1)=0.
3737    bn(2,2)=(-derin(1,1)*vjn(2,1)+derin(2,1)*vjn(1,1))/vjacon
3738    bn(2,3)=0.
3739    bn(2,4)=(-derin(1,2)*vjn(2,1)+derin(2,2)*vjn(1,1))/vjacon
3740    bn(2,5)=0.
3741    bn(2,6)=(-derin(1,3)*vjn(2,1)+derin(2,3)*vjn(1,1))/vjacon
3742    bn(2,7)=0.
3743    bn(2,8)=(-derin(1,4)*vjn(2,1)+derin(2,4)*vjn(1,1))/vjacon
3744c for xy component only
3745    bn(3,1)=(-derin(1,1)*vjn(2,1)+derin(2,1)*vjn(1,1))/vjacon
3746    bn(3,2)=( derin(1,1)*vjn(2,2)-derin(2,1)*vjn(1,2))/vjacon
3747    bn(3,3)=(-derin(1,2)*vjn(2,1)+derin(2,2)*vjn(1,1))/vjacon
3748    bn(3,4)=( derin(1,2)*vjn(2,2)-derin(2,2)*vjn(1,2))/vjacon
3749    bn(3,5)=(-derin(1,3)*vjn(2,1)+derin(2,3)*vjn(1,1))/vjacon
3750    bn(3,6)=( derin(1,3)*vjn(2,2)-derin(2,3)*vjn(1,2))/vjacon
<<<PAGE 230>>>
3751    bn(3,7)=(-derin(1,4)*vjn(2,1)+derin(2,4)*vjn(1,1))/vjacon
3752    bn(3,8)=( derin(1,4)*vjn(2,2)-derin(2,4)*vjn(1,2))/vjacon
3753    do 40 i=1,8
3754    strainxx=strainxx+bn(1,i)*u(i)
3755    strainyy=strainyy+bn(2,i)*u(i)
3756    strainxy=strainxy+bn(3,i)*u(i)/2.
3757 40  continue
3758    return
3759    end
3760
3761
3762    subroutine pevalue(k,x1,y1,x2,y2,x3,y3,x4,y4,
3763   .               u1,v1,u2,v2,u3,v3,u4,v4,p)
3764    implicit double precision (a-h,o-z)
3765    dimension xi(1),eta(1),x(4),y(4),u(8),bn(3,8),
3766   .          derin(2,4),vjn(2,2)
3767    common/fconst/fmode(3,3),viscos,dlambda
3768    data xi   / 0./
3769    data eta  / 0./
3770    x(1)=x1
3771    y(1)=y1
3772    x(2)=x2
3773    y(2)=y2
3774    x(3)=x3
3775    y(3)=y3
3776    x(4)=x4
3777    y(4)=y4
3778    u(1)=u1
3779    u(2)=v1
3780    u(3)=u2
3781    u(4)=v2
3782    u(5)=u3
3783    u(6)=v3
3784    u(7)=u4
3785    u(8)=v4
3786    strainxx=0.
3787    strainyy=0.
3788    p=0.
3789    ixi=1
3790    ieta=1
3791c the derivatives using usual shape functions
3792    derin(1,1)=-(1.-eta(ieta))/4.
3793    derin(1,2)= (1.-eta(ieta))/4.
3794    derin(1,3)= (1.+eta(ieta))/4.
3795    derin(1,4)=-(1.+eta(ieta))/4.
3796
3797    derin(2,1)=-(1.-xi(ixi))/4.
3798    derin(2,2)=-(1.+xi(ixi))/4.
3799    derin(2,3)= (1.+xi(ixi))/4.
3800    derin(2,4)= (1.-xi(ixi))/4.
<<<PAGE 231>>>
3801c initilize the jacobian matrix
3802    do 50 i=1,2
3803    do 60 j=1,2
3804    vjn(i,j)=0.
380560  continue
380650  continue
3807c define jacobian components
3808    do 100 nn=1,4
3809c jacobian of usual shape functions
3810    vjn(1,1)=vjn(1,1)+derin(1,nn)*x(nn)
3811    vjn(1,2)=vjn(1,2)+derin(1,nn)*y(nn)
3812    vjn(2,1)=vjn(2,1)+derin(2,nn)*x(nn)
3813    vjn(2,2)=vjn(2,2)+derin(2,nn)*y(nn)
3814100  continue
3815c calculate the jacobian $ bold j$
3816    vjacon=vjn(1,1)*vjn(2,2)-vjn(1,2)*vjn(2,1)
3817c calculate the b matrix components $bold b$ using usual shape functions
3818c for xx component only
3819    bn(1,1)=(derin(1,1)*vjn(2,2)-derin(2,1)*vjn(1,2))/vjacon
3820    bn(1,2)=0.
3821    bn(1,3)=(derin(1,2)*vjn(2,2)-derin(2,2)*vjn(1,2))/vjacon
3822    bn(1,4)=0.
3823    bn(1,5)=(derin(1,3)*vjn(2,2)-derin(2,3)*vjn(1,2))/vjacon
3824    bn(1,6)=0.
3825    bn(1,7)=(derin(1,4)*vjn(2,2)-derin(2,4)*vjn(1,2))/vjacon
3826    bn(1,8)=0.
3827c for yy component only
3828    bn(2,1)=0.
3829    bn(2,2)=(-derin(1,1)*vjn(2,1)+derin(2,1)*vjn(1,1))/vjacon
3830    bn(2,3)=0.
3831    bn(2,4)=(-derin(1,2)*vjn(2,1)+derin(2,2)*vjn(1,1))/vjacon
3832    bn(2,5)=0.
3833    bn(2,6)=(-derin(1,3)*vjn(2,1)+derin(2,3)*vjn(1,1))/vjacon
3834    bn(2,7)=0.
3835    bn(2,8)=(-derin(1,4)*vjn(2,1)+derin(2,4)*vjn(1,1))/vjacon
3836c for xy component only
3837    bn(3,1)=(-derin(1,1)*vjn(2,1)+derin(2,1)*vjn(1,1))/vjacon
3838    bn(3,2)=( derin(1,1)*vjn(2,2)-derin(2,1)*vjn(1,2))/vjacon
3839    bn(3,3)=(-derin(1,2)*vjn(2,1)+derin(2,2)*vjn(1,1))/vjacon
3840    bn(3,4)=( derin(1,2)*vjn(2,2)-derin(2,2)*vjn(1,2))/vjacon
3841    bn(3,5)=(-derin(1,3)*vjn(2,1)+derin(2,3)*vjn(1,1))/vjacon
3842    bn(3,6)=( derin(1,3)*vjn(2,2)-derin(2,3)*vjn(1,2))/vjacon
3843    bn(3,7)=(-derin(1,4)*vjn(2,1)+derin(2,4)*vjn(1,1))/vjacon
3844    bn(3,8)=( derin(1,4)*vjn(2,2)-derin(2,4)*vjn(1,2))/vjacon
3845    do 40 i=1,8
3846    strainxx=strainxx+bn(1,i)*u(i)
3847    strainyy=strainyy+bn(2,i)*u(i)
3848 40  continue
3849    p=-dlambda*(strainxx+strainyy)/4.
3850    return
<<<PAGE 232>>>
3851    end
3852
3853
3854    function shape(k,x1,y1,x2,y2,x3,y3,x4,y4,
3855   .               data1,data2,data3,data4)
3856    implicit double precision (a-h,o-z)
3857    dimension x(4),y(4),xi(2),eta(2),shapn(4),data(4)
3858    data xi   / -0.57735026,0.57735026/
3859    data eta  / -0.57735026,0.57735026/
3860    x(1)=x1
3861    y(1)=y1
3862    x(2)=x2
3863    y(2)=y2
3864    x(3)=x3
3865    y(3)=y3
3866    x(4)=x4
3867    y(4)=y4
3868    data(1)=data1
3869    data(2)=data2
3870    data(3)=data3
3871    data(4)=data4
3872    shape=0.
3873c define the order of the point
3874    if(k.eq.1)then
3875    ixi =1
3876    ieta=1
3877    end if
3878    if(k.eq.2)then
3879    ixi =2
3880    ieta=1
3881    end if
3882    if(k.eq.3)then
3883    ixi =2
3884    ieta=2
3885    end if
3886    if(k.eq.4)then
3887    ixi =1
3888    ieta=2
3889    end if
3890    shapn(1)=(1.-xi(ixi))*(1.-eta(ieta))/4.
3891    shapn(2)=(1.+xi(ixi))*(1.-eta(ieta))/4.
3892    shapn(3)=(1.+xi(ixi))*(1.+eta(ieta))/4.
3893    shapn(4)=(1.-xi(ixi))*(1.+eta(ieta))/4.
3894    shape=data(1)*shapn(1)+data(2)*shapn(2)+
3895   .    data(3)*shapn(3)+data(4)*shapn(4)
3896    return
3897    end
3898
3899
3900    subroutine smodulus(theta0,x,y)
<<<PAGE 233>>>
3901    implicit double precision (a-h,o-z)
3902    character*50 id,tpath,eppath,cctpath,coupath,pcase,matpath,nrun,
3903   .          nvid,pnvid,cname,epcase
3904    common/path/id,tpath,eppath,cctpath,coupath,pcase,matpath,nrun,
3905   .          nvid,pnvid,cname,epcase
3906    common/sconst/emode(3,3),rmu,rlambda,e,poisson,bulk,expcof
3907    common/t/ne,inode,stemp,ftemp
3908c constant material constant
3909c based on
3910c  E=3.e05
3911c  nu=0.3
3912    expcof=1.17e-05
3913    stemp0=stemp
3914    theta=theta0-273.
3915    rmu=1.15385e05
3916    bulk=2.5e05
3917    rlambda=bulk-0.6666666666*rmu
3918    poisson=(3.*bulk-2.*rmu)/(6.*bulk+2.*rmu)
3919    e=9.*bulk*rmu/(3.*bulk+rmu)
3920
3921    if(theta.ge.stemp0.and.theta.lt.ftemp)then
3922    rmu=1.15385e05+(1.15385e05-1.e-04)/(stemp0-ftemp)*(theta-stemp0)
3923    bulk=2.5e05+(2.5e05-0.1e05)/(stemp0-ftemp)*(theta-stemp0)
3924    rlambda=bulk-0.6666666666*rmu
3925    poisson=(3.*bulk-2.*rmu)/(6.*bulk+2.*rmu)
3926    e=9.*bulk*rmu/(3.*bulk+rmu)
3927    end if
3928
3929    if(theta.ge.ftemp)then
3930    rmu=1.e-04
3931    bulk=0.1e5
3932    rlambda=bulk-0.6666666666*rmu
3933    poisson=(3.*bulk-2.*rmu)/(6.*bulk+2.*rmu)
3934    e=9.*bulk*rmu/(3.*bulk+rmu)
3935    end if
3936
3937c check for inhomogeneous problem
3938c    r=sqrt(x*x+y*y)
3939c    if(r.le.1.e-02)then
3940c    e=3.e05
3941c    poisson=0.3
3942c    end if
3943c    if(r.gt.1.e-02)then
3944c    e=2.e05
3945c    poisson=0.35
3946c    end if
3947c    rmu=e/(2.*(1.+poisson))
3948c plane strain relation
3949    if(pcase.eq.'plane strain')rlambda=rlambda
3950c plane stress relation
<<<PAGE 234>>>
3951    if(pcase.eq.'plane stress')
3952   .rlambda=2.*rlambda*rmu/(2.*rmu+rlambda)
3953c elastic modulus for solid
3954    emode(1,1)=2.*rmu+rlambda
3955    emode(1,2)=rlambda
3956    emode(3,3)=rmu
3957    emode(1,3)=0.
3958    emode(2,3)=0.
3959c symmetric parts
3960    emode(2,1)=emode(1,2)
3961    emode(2,2)=emode(1,1)
3962    emode(3,1)=emode(1,3)
3963    emode(3,2)=emode(2,3)
3964    return
3965    end
3966
3967
3968    subroutine thermo(theta0)
3969    implicit double precision (a-h,o-z)
3970    character*50 id,tpath,eppath,cctpath,coupath,pcase,matpath,nrun,
3971   .          nvid,pnvid,cname,epcase
3972    common/path/id,tpath,eppath,cctpath,coupath,pcase,matpath,nrun,
3973   .          nvid,pnvid,cname,epcase
3974    common/geometry/nnode,nelem,time,dtime,beta,nbc,nbcq,nbct,ierr
3975    common/tconst/scond,fcond,scv,fcv,convection
3976    theta=theta0-273.
3977c coefficient of coefficient and convection (W/m^2 K)
3978    convection=48.41
3979    scond=46.1
3980    fcond=27.2
3981    if(time.ge.25.)convection=484.1
3982    if(matpath.eq.'constant')then
3983c heat conductivity W/(m K)
3984    scond=46.1
3985    fcond=27.2
3986c specific heat J/(kg m)
3987    scv=477.
3988    fcv=477.
3989    end if
3990    if(matpath.eq.'nonconstant')then
3991c heat conductiviey W/(m K)
3992    scond=tscond(theta)
3993c specific heat J/(kg m)
3994    scv=tscv(theta)
3995    end if
3996    return
3997    end
3998
3999
4000    function tscond(theta)
<<<PAGE 235>>>
4001    implicit double precision (a-h,o-z)
4002    if(theta.le.100.)tscond=46.1
4003    if(theta.gt.100..and.theta.le.800.)tscond=46.1-0.02728*(theta-100.)
4004    if(theta.ge.800.)tscond=27.
4005    return
4006    end
4007
4008
4009    function tscv(theta)
4010    implicit double precision (a-h,o-z)
4011    if(theta.le.100.)tscv=477.
4012    if(theta.gt.100..and.theta.le.800.)tscv=477.+0.491428*(theta-100.)
4013    if(theta.ge.800.)tscv=821.
4014    return
4015    end
4016
4017
4018    subroutine soutput
4019    implicit double precision (a-h,o-z)
4020    parameter(nmax=225,nemax=196,nbmax=60)
4021    dimension x(4),y(4)
4022    character*50 id,tpath,eppath,cctpath,coupath,pcase,matpath,nrun,
4023   .          nvid,pnvid,cname,epcase
4024    common/path/id,tpath,eppath,cctpath,coupath,pcase,matpath,nrun,
4025   .          nvid,pnvid,cname,epcase
4026    common/shape/xcod(nmax),ycod(nmax),iel(nemax,4)
4027    common/geometry/nnode,nelem,time,dtime,beta,nbc,nbcq,nbct,ierr
4028    common/solid/su(2*nmax),du(2*nmax),psu(2*nmax)
4029    common/volume/sfrac(nmax),ffrac(nmax),sdensity(nmax),fdensity(nmax)
4030    common/s_stress/ssigmxx(nemax,4),ssigmyy(nemax,4),
4031   .          ssigmxy(nemax,4),ssigmzz(nemax,4)
4032    common/s_strain/dstrnxx(nemax,4),dstrnyy(nemax,4),
4033   .          dstrnxy(nemax,4),dstrnzz(nemax,4),
4034   .          dstrnexx(nemax,4),dstrneyy(nemax,4),
4035   .          dstrnexy(nemax,4),dstrnezz(nemax,4),
4036   .          dstrnpxx(nemax,4),dstrnpyy(nemax,4),
4037   .          dstrnpxy(nemax,4),dstrnpzz(nemax,4),pwork(nemax,4)
4038    common/tstrain/tstrnexx(nemax,4),tstrneyy(nemax,4),
4039   .          tstrnexy(nemax,4),tstrnezz(nemax,4),
4040   .          tstrnpxx(nemax,4),tstrnpyy(nemax,4),
4041   .          tstrnpxy(nemax,4),tstrnpzz(nemax,4),
4042   .          tstrnxx(nemax,4),tstrnyy(nemax,4),
4043   .          tstrnxy(nemax,4),
4044   .          p_zone(nemax,4)
4045    write(10,*)'The current time is ',time
4046    write(10,*)'node #  dispx dispy'
4047    do 10 i=1,nnode
4048    write(10,101)i,du(2*i-1),du(2*i)
4049 10  continue
4050c print out then elemental value
<<<PAGE 236>>>
4051    write(10,*)
4052   .' # strainxx  strainyy  strainxy  stressxx  stressyy  stressxy'
4053    if(eppath.eq.'thermoviscoplastic')then
4054    write(12,*)'The current time is ',time
4055    write(12,*)'#  dstrnexx  dstrtneyy  dstrnexy  dstrnezz ',
4056   .         '  dstrnpxx  dstrnpyy  dstrnpxy  dstrnpzz pwork'
4057    end if
4058    write(10,*)'in determining stress, the time is ',time
4059    do 20 ne=1,nelem
4060    x(1)=xcod(iel(ne,1))
4061    x(2)=xcod(iel(ne,2))
4062    x(3)=xcod(iel(ne,3))
4063    x(4)=xcod(iel(ne,4))
4064    y(1)=ycod(iel(ne,1))
4065    y(2)=ycod(iel(ne,2))
4066    y(3)=ycod(iel(ne,3))
4067    y(4)=ycod(iel(ne,4))
4068    fraction=(sfrac(iel(ne,1))+sfrac(iel(ne,2))+
4069   .          sfrac(iel(ne,3))+sfrac(iel(ne,4)))/4.
4070c strain component
4071    strnxx=velem(x,y,
4072   .  tstrnxx(ne,1),tstrnxx(ne,2),tstrnxx(ne,3),tstrnxx(ne,4))
4073    strnyy=velem(x,y,
4074   .  tstrnyy(ne,1),tstrnyy(ne,2),tstrnyy(ne,3),tstrnyy(ne,4))
4075    strnxy=velem(x,y,
4076   .  tstrnxy(ne,1),tstrnxy(ne,2),tstrnxy(ne,3),tstrnxy(ne,4))
4077c stress component
4078    strsxx=fraction*velem(x,y,
4079   .  ssigmxx(ne,1),ssigmxx(ne,2),ssigmxx(ne,3),ssigmxx(ne,4))
4080    strsyy=fraction*velem(x,y,
4081   .  ssigmyy(ne,1),ssigmyy(ne,2),ssigmyy(ne,3),ssigmyy(ne,4))
4082    strsxy=fraction*velem(x,y,
4083   .  ssigmxy(ne,1),ssigmxy(ne,2),ssigmxy(ne,3),ssigmxy(ne,4))
4084    strszz=fraction*velem(x,y,
4085   .  ssigmzz(ne,1),ssigmzz(ne,2),ssigmzz(ne,3),ssigmzz(ne,4))
4086    write(10,404)ne,strnxx,strnyy,strnxy,
4087   .          strsxx,strsyy,strsxy,strszz
4088c    write(10,404)ne,strsxx,strsyy,strszz
4089 404  format(i3,7(',',e10.4))
4090c inelastic component
4091    if(eppath.eq.'thermoviscoplastic')then
4092c elastic component
4093    strnexx=fraction*velem(x,y,
4094   .  dstrnexx(ne,1),dstrnexx(ne,2),dstrnexx(ne,3),dstrnexx(ne,4))
4095    strneyy=fraction*velem(x,y,
4096   .  dstrneyy(ne,1),dstrneyy(ne,2),dstrneyy(ne,3),dstrneyy(ne,4))
4097    strnexy=fraction*velem(x,y,
4098   .  dstrnexy(ne,1),dstrnexy(ne,2),dstrnexy(ne,3),dstrnexy(ne,4))
4099    strnezz=fraction*velem(x,y,
4100   .  dstrnezz(ne,1),dstrnezz(ne,2),dstrnezz(ne,3),dstrnezz(ne,4))
<<<PAGE 237>>>
4101c plastic component
4102    strnpxx=fraction*velem(x,y,
4103   .  dstrnpxx(ne,1),dstrnpxx(ne,2),dstrnpxx(ne,3),dstrnpxx(ne,4))
4104    strnpyy=fraction*velem(x,y,
4105   .  dstrnpyy(ne,1),dstrnpyy(ne,2),dstrnpyy(ne,3),dstrnpyy(ne,4))
4106    strnpxy=fraction*velem(x,y,
4107   .  dstrnpxy(ne,1),dstrnpxy(ne,2),dstrnpxy(ne,3),dstrnpxy(ne,4))
4108    strnpzz=fraction*velem(x,y,
4109   .  dstrnpzz(ne,1),dstrnpzz(ne,2),dstrnpzz(ne,3),dstrnpzz(ne,4))
4110c plastic zone
4111    plastic_zone=fraction*velem(x,y,
4112   .  p_zone(ne,1),p_zone(ne,2),p_zone(ne,3),p_zone(ne,4))
4113c plastic wrok term
4114    work=fraction*velem(x,y,
4115   .  pwork(ne,1),pwork(ne,2),pwork(ne,3),pwork(ne,4))
4116c    write(12,202)ne,strnexx,strneyy,strnexy,strnezz,
4117c   .          strnpxx,strnpyy,strnpxy,strnpzz,work,plastic_zone
4118    write(12,202)ne,work,plastic_zone
4119    end if
4120 20  continue
4121 202 format(i3,2(',',e10.4))
4122    return
4123    end
4124
4125
4126
4127    subroutine foutput
4128    implicit double precision (a-h,o-z)
4129    parameter(nmax=225,nemax=196,nbmax=60)
4130    dimension x(4),y(4)
4131    common/shape/xcod(nmax),ycod(nmax),iel(nemax,4)
4132    common/geometry/nnode,nelem,time,dtime,beta,nbc,nbcq,nbct,ierr
4133    common/fluid/fv(2*nmax),cfk(2*nmax),pfk(2*nmax)
4134    common/f_stress/fsigmxx(nemax,4),fsigmyy(nemax,4),
4135   .          fsigmxy(nemax,4),fsigmzz(nemax,4)
4136    common/f_strain/fstrnxx(nemax,4),fstrnyy(nemax,4),
4137   .          fstrnxy(nemax,4),fstrnzz(nemax,4)
4138    write(11,*)'The current time is ',time
4139    write(11,*)'node #  velocity_x  velocity_y'
4140    k=0
4141c   do 10 i=1,211,15
4142c   do 20 j=0,8
4143c   ij=i+j
4144c   k=k+1
4145c   write(11,101)k,fv(2*ij-1),fv(2*ij)
4146c 20  continue
4147c 10  continue
4148    do 10 i=1,nnode
4149    write(11,101)i,fv(2*i-1),fv(2*i)
4150 10  continue
<<<PAGE 238>>>
4151c print out then elemental value
4152 101  format(i3,2(',',e10.4))
4153    write(11,*)
4154   .' # strainxx  strainyy  strainxy  stressxx  stressyy  stressxy',
4155   .' pressure'
4156    do 30 ne=1,nelem
4157    x(1)=xcod(iel(ne,1))
4158    x(2)=xcod(iel(ne,2))
4159    x(3)=xcod(iel(ne,3))
4160    x(4)=xcod(iel(ne,4))
4161    y(1)=ycod(iel(ne,1))
4162    y(2)=ycod(iel(ne,2))
4163    y(3)=ycod(iel(ne,3))
4164    y(4)=ycod(iel(ne,4))
4165    fraction=1.
4166c strain component
4167    strnxx=fraction*velem(x,y,
4168   .  fstrnxx(ne,1),fstrnxx(ne,2),fstrnxx(ne,3),fstrnxx(ne,4))
4169    strnyy=fraction*velem(x,y,
4170   .  fstrnyy(ne,1),fstrnyy(ne,2),fstrnyy(ne,3),fstrnyy(ne,4))
4171    strnxy=fraction*velem(x,y,
4172   .  fstrnxy(ne,1),fstrnxy(ne,2),fstrnxy(ne,3),fstrnxy(ne,4))
4173c stress component
4174    strsxx=fraction*velem(x,y,
4175   .  fsigmxx(ne,1),fsigmxx(ne,2),fsigmxx(ne,3),fsigmxx(ne,4))
4176    strsyy=fraction*velem(x,y,
4177   .  fsigmyy(ne,1),fsigmyy(ne,2),fsigmyy(ne,3),fsigmyy(ne,4))
4178    strsxy=fraction*velem(x,y,
4179   .  fsigmxy(ne,1),fsigmxy(ne,2),fsigmxy(ne,3),fsigmxy(ne,4))
4180    p=-(strsxx+strsyy)/2.
4181c    write(11,404)ne,strnxx,strnyy,strnxy,strsxx,strsyy,strsxy,p
4182 30  continue
4183c 404  format(i3,7(',',e10.4))
4184    return
4185    end
4186
4187
4188
4189    function velem(x,y,vint1,vint2,vint3,vint4)
4190    implicit double precision (a-h,o-z)
4191    dimension vint(4),x(4),y(4),xi(2),eta(2),
4192   .          derin(2,4),vjn(2,2)
4193    data xi   / -0.57735026,0.57735026/
4194    data eta  / -0.57735026,0.57735026/
4195    vint(1)=vint1
4196    vint(2)=vint2
4197    vint(3)=vint3
4198    vint(4)=vint4
4199c reset the volume dv
4200    dvolume=0.
<<<PAGE 239>>>
4201c reset the value
4202    velem=0.
4203c for every single element
4204    do 20 k=1,4
4205c define the order of the point
4206    if(k.eq.1)then
4207    ixi =1
4208    ieta=1
4209    end if
4210    if(k.eq.2)then
4211    ixi =2
4212    ieta=1
4213    end if
4214    if(k.eq.3)then
4215    ixi =2
4216    ieta=2
4217    end if
4218    if(k.eq.4)then
4219    ixi =1
4220    ieta=2
4221    end if
4222c the derivatives using usual shape functions
4223    derin(1,1)=-(1.-eta(ieta))/4.
4224    derin(1,2)= (1.-eta(ieta))/4.
4225    derin(1,3)= (1.+eta(ieta))/4.
4226    derin(1,4)=-(1.+eta(ieta))/4.
4227
4228    derin(2,1)=-(1.-xi(ixi))/4.
4229    derin(2,2)=-(1.+xi(ixi))/4.
4230    derin(2,3)= (1.+xi(ixi))/4.
4231    derin(2,4)= (1.-xi(ixi))/4.
4232c initilize the jacobian matrix
4233    do 50 i=1,2
4234    do 60 j=1,2
4235    vjn(i,j)=0.
423660  continue
423750  continue
4238c define jacobian components
4239    do 100 nn=1,4
4240c jacobian of usual shape functions
4241    vjn(1,1)=vjn(1,1)+derin(1,nn)*x(nn)
4242    vjn(1,2)=vjn(1,2)+derin(1,nn)*y(nn)
4243    vjn(2,1)=vjn(2,1)+derin(2,nn)*x(nn)
4244    vjn(2,2)=vjn(2,2)+derin(2,nn)*y(nn)
4245100  continue
4246c calculate the jacobian $ bold j$
4247    vjacon=vjn(1,1)*vjn(2,2)-vjn(1,2)*vjn(2,1)
4248    dvolume=dvolume+vjacon
4249    velem=velem+vint(k)*vjacon
425020   continue
<<<PAGE 240>>>
4251c divided by volume dv
4252    velem=velem/dvolume
4253    return
4254    end
4255
4256
4257    subroutine dump
4258    implicit double precision (a-h,o-z)
4259    parameter(nmax=225,nemax=196,nbmax=60)
4260    character*40 sbc(2*nmax)
4261    character*40 fbc(2*nmax)
4262    character*50 id,tpath,eppath,cctpath,coupath,pcase,matpath,nrun,
4263   .          nvid,pnvid,cname,epcase
4264    character*4 bcq(nbmax)
4265    common/path/id,tpath,eppath,cctpath,coupath,pcase,matpath,nrun,
4266   .          nvid,pnvid,cname,epcase
4267    common/geometry/nnode,nelem,time,dtime,beta,nbc,nbcq,nbct,ierr
4268    common/shape/xcod(nmax),ycod(nmax),iel(nemax,4)
4269    common/temperature/theta(nmax),gtheta(nmax),ptheta(nmax),
4270   .          dtheta(nmax),ptk3(nmax),tk3(nmax)
4271    common/t_boundary/bcq,itbd(nbmax,2),valueq(nbmax,2),ielt(nbmax),
4272   .          valuet(nbmax)
4273    common/s_boundary/sbc,svalue(2*nmax)
4274    common/f_boundary/fbc,fvalue(2*nmax)
4275    common/phase/strnph(nmax),pstrnph(nmax),dstrnph(nmax),dvf(nmax),
4276   .          va(nmax),vb(nmax),vf(nmax),vp(nmax),vm(nmax),tmax(nmax)
4277    common/solid/su(2*nmax),du(2*nmax),psu(2*nmax)
4278    common/fluid/fv(2*nmax),cfk(2*nmax),pfk(2*nmax)
4279    common/s_stress/ssigmxx(nemax,4),ssigmyy(nemax,4),
4280   .          ssigmxy(nemax,4),ssigmzz(nemax,4)
4281    common/s_strain/dstrnxx(nemax,4),dstrnyy(nemax,4),
4282   .          dstrnxy(nemax,4),dstrnzz(nemax,4),
4283   .          dstrnexx(nemax,4),dstrneyy(nemax,4),
4284   .          dstrnexy(nemax,4),dstrnezz(nemax,4),
4285   .          dstrnpxx(nemax,4),dstrnpyy(nemax,4),
4286   .          dstrnpxy(nemax,4),dstrnpzz(nemax,4),pwork(nemax,4)
4287    common/tstrain/tstrnexx(nemax,4),tstrneyy(nemax,4),
4288   .          tstrnexy(nemax,4),tstrnezz(nemax,4),
4289   .          tstrnpxx(nemax,4),tstrnpyy(nemax,4),
4290   .          tstrnpxy(nemax,4),tstrnpzz(nemax,4),
4291   .          tstrnxx(nemax,4),tstrnyy(nemax,4),
4292   .          tstrnxy(nemax,4),
4293   .          p_zone(nemax,4)
4294    common/f_stress/fsigmxx(nemax,4),fsigmyy(nemax,4),
4295   .          fsigmxy(nemax,4),fsigmzz(nemax,4)
4296    common/f_strain/fstrnxx(nemax,4),fstrnyy(nemax,4),
4297   .          fstrnxy(nemax,4),fstrnzz(nemax,4)
4298    common/back/omegaxx(nemax,4),omegayy(nemax,4),
4299   .          omegaxy(nemax,4),omegazz(nemax,4)
4300
