<<<PAGE 199>>>
<line 2201: not visible — left edge of page cut off in photo>
2202 <cut>acobian
2203 <cut>1,1)*vjn(2,2)-vjn(1,2)*vjn(2,1)
2204 <cut>e functions and usual shape function
2205 <cut>rin(1,1)*vjn(2,2)-derin(2,1)*vjn(1,2))/vjacon
2206 <cut>erin(1,2)*vjn(2,2)-derin(2,2)*vjn(1,2))/vjacon
2207 <cut>erin(1,3)*vjn(2,2)-derin(2,3)*vjn(1,2))/vjacon
2208 <cut>derin(1,4)*vjn(2,2)-derin(2,4)*vjn(1,2))/vjacon
2209 <cut>derin(1,1)*vjn(2,1)+derin(2,1)*vjn(1,1))/vjacon
2210 <cut>-derin(1,2)*vjn(2,1)+derin(2,2)*vjn(1,1))/vjacon
2211 <cut>-derin(1,3)*vjn(2,1)+derin(2,3)*vjn(1,1))/vjacon
2212 <cut>(-derin(1,4)*vjn(2,1)+derin(2,4)*vjn(1,1))/vjacon
2213 <cut>ne matrix b
2214 <cut>)=dn1x
2215 <cut>3)=dn2x
2216 <cut>5)=dn3x
2217 <cut>,7)=dn4x
2218
2219 <cut>2,2)=dn1y
2220 <cut>2,4)=dn2y
2221 <cut>(2,6)=dn3y
2222 <cut>(2,8)=dn4y
2223
2224      b(3,1)=dn1y
2225      b(3,2)=dn1x
2226      b(3,3)=dn2y
2227      b(3,4)=dn2x
2228      b(3,5)=dn3y
2229      b(3,6)=dn3x
2230      b(3,7)=dn4y
2231      b(3,8)=dn4x
2232c accumulate the submatrix
2233      do 200 i=1,8
2234      do 210 k=1,3
2235      do 220 l=1,3
2236      do 230 j=1,8
2237c formulate the submatrix associated with displacement increment
2238c 8 x 8
2239      sk(i,j)=sk(i,j)+b(k,i)*emode(k,l)*b(l,j)*vjacon
2240 230  continue
2241c formulate the submatrix associated with viscoplastic strains
2242c 8 x 1
2243      skvp(i)=skvp(i)+b(k,i)*pemode(k,l)*dstrnp(l,kk)*vjacon
2244 220  continue
2245 210  continue
2246c formulate the submatrix associated with dilational inelastic strain
2247c 8 x 1 = (8 x 1 ) x (1 x 1)
2248      skdi(i)=skdi(i)+(b(1,i)+b(2,i))*
2249     .           (pemode(1,1)+pemode(1,2))*(dthstn+depsph)*vjacon
2250 200  continue
<<<PAGE 200>>>
2251 70   continue
2252 60   continue
2253      return
2254      end
2255
2256
2257
2258      subroutine formf(niterate)
2259      implicit double precision (a-h,o-z)
2260      parameter(nmax=225,nemax=196,nbmax=60)
2261      character*40 fbc(2*nmax)
2262      character*4 bcq(nbmax)
2263      common/f_boundary/fbc,fvalue(2*nmax)
2264      common/matrix/sf1(2*nmax,2*nmax),sf3(2*nmax)
2265      common/geometry/nnode,nelem,time,dtime,beta,nbc,nbcq,nbct,ierr
2266      common/shape/xcod(nmax),ycod(nmax),iel(nemax,4)
2267      common/volume/sfrac(nmax),ffrac(nmax),sdensity(nmax),fdensity(nmax)
2268      common/temperature/theta(nmax),gtheta(nmax),ptheta(nmax),
2269     .            dtheta(nmax),ptk3(nmax),tk3(nmax)
2270      common/t_boundary/bcq,itbd(nbmax,2),valueq(nbmax,2),ielt(nbmax),
2271     .            valuet(nbmax)
2272      common/fluid/fv(2*nmax),cfk(2*nmax),pfk(2*nmax)
2273      common/solid/su(2*nmax),du(2*nmax),psu(2*nmax)
2274      common/f_link/svx(4),svy(4),fvx(4),fvy(4),fin1(8,8),fin2(8),
2275     .            fk(8,8),fk1(8,8),fk2(8,8),fk3(8),fk4(8),fsource(8)
2276      common/ftension/ften(2)
2277c initialize the matrix
2278      do 10 j=1,2*nnode
2279      do 20 i=1,2*nnode
2280      sf1(i,j)=0.
2281 20   continue
2282      sf3(j)=0.
2283c replace the previous value and initialize
2284      pfk(j)=cfk(j)
2285      cfk(j)=0.
2286 10   continue
2287c calculating the matrics components
2288      do 50 ne=1,nelem
2289      ip1=iel(ne,1)
2290      ip2=iel(ne,2)
2291      ip3=iel(ne,3)
2292      ip4=iel(ne,4)
2293c raplce the global fluid velocity to local element
2294      fvx(1)=fv(2*ip1-1)
2295      fvy(1)=fv(2*ip1  )
2296      fvx(2)=fv(2*ip2-1)
2297      fvy(2)=fv(2*ip2  )
2298      fvx(3)=fv(2*ip3-1)
2299      fvy(3)=fv(2*ip3  )
2300      fvx(4)=fv(2*ip4-1)
<<<PAGE 201>>>
2301      fvy(4)=fv(2*ip4  )
2302c determine the real incremental solid velocity
2303      svx(1)=du(2*ip1-1)/dtime
2304      svy(1)=du(2*ip1  )/dtime
2305      svx(2)=du(2*ip2-1)/dtime
2306      svy(2)=du(2*ip2  )/dtime
2307      svx(3)=du(2*ip3-1)/dtime
2308      svy(3)=du(2*ip3  )/dtime
2309      svx(4)=du(2*ip4-1)/dtime
2310      svy(4)=du(2*ip4  )/dtime
2311      call fshape(xcod(ip1),ycod(ip1),xcod(ip2),ycod(ip2),
2312     .            xcod(ip3),ycod(ip3),xcod(ip4),ycod(ip4),
2313     .           theta(ip1), theta(ip2), theta(ip3), theta(ip4),
2314     .          dtheta(ip1),dtheta(ip2),dtheta(ip3),dtheta(ip4),
2315     .  fdensity(ip1),fdensity(ip2),fdensity(ip3),fdensity(ip4),
2316     .  ffrac(ip1),ffrac(ip2),ffrac(ip3),ffrac(ip4))
2317c accumulate the submatrics
2318      do 60 i=1,4
2319      ip=iel(ne,i)
2320      do 70 j=1,4
2321      jp=iel(ne,j)
2322c the matrix associated with acceleration term
2323c the matrix associated with convective term and stiffness
2324      sf1(2*ip-1,2*jp-1)=sf1(2*ip-1,2*jp-1)+
2325     .      fk(2*i-1,2*j-1)*dtime
2326     .+(beta*fk1(2*i-1,2*j-1)+(1.-beta)*fk2(2*i-1,2*j-1))*dtime
2327     .    +fin1(2*i-1,2*j-1)
2328
2329      sf1(2*ip-1,2*jp  )=sf1(2*ip-1,2*jp  )+
2330     .      fk(2*i-1,2*j  )*dtime
2331     .+(beta*fk1(2*i-1,2*j  )+(1.-beta)*fk2(2*i-1,2*j  ))*dtime
2332     .    +fin1(2*i-1,2*j  )
2333
2334      sf1(2*ip  ,2*jp-1)=sf1(2*ip  ,2*jp-1)+
2335     .      fk(2*i  ,2*j-1)*dtime
2336     .+(beta*fk1(2*i  ,2*j-1)+(1.-beta)*fk2(2*i  ,2*j-1))*dtime
2337     .    +fin1(2*i  ,2*j-1)
2338
2339      sf1(2*ip  ,2*jp  )=sf1(2*ip  ,2*jp  )+
2340     .      fk(2*i  ,2*j  )*dtime
2341     .+(beta*fk1(2*i  ,2*j  )+(1.-beta)*fk2(2*i  ,2*j  ))*dtime
2342     .    +fin1(2*i  ,2*j  )
2343
2344c the matrix associated with convective term and stiffness
2345 70   continue
2346      sf3(2*ip-1)=sf3(2*ip-1)
2347     .                  +fin2(2*i-1)
2348     .          -(1.-beta)*fk3(2*i-1)*dtime
2349      sf3(2*ip  )=sf3(2*ip  )
2350     .                  +fin2(2*i  )
<<<PAGE 202>>>
2351     .          -(1.-beta)*fk3(2*i  )*dtime
2352c body force term
2353      cfk(2*ip-1)=cfk(2*ip-1)+fsource(2*i-1)
2354      cfk(2*ip  )=cfk(2*ip  )+fsource(2*i  )
2355 60   continue
2356 50   continue
2357c adding the fluid surface tension term
2358      do 300 nb=1,nbcq
2359      if(bcq(nb).eq.'weld')then
2360      call ftension(xcod(itbd(nb,1)),ycod(itbd(nb,1)),
2361     .            xcod(itbd(nb,2)),ycod(itbd(nb,2)),
2362     .          theta(itbd(nb,1)),theta(itbd(nb,2)),
2363     .          ffrac(itbd(nb,1)),ffrac(itbd(nb,2)))
2364c only x component has such surface tension
2365c store the current boundary value
2366      cfk(2*itbd(nb,1)-1)=cfk(2*itbd(nb,1)-1)+ften(1)
2367      cfk(2*itbd(nb,2)-1)=cfk(2*itbd(nb,2)-1)+ften(2)
2368      end if
2369 300  continue
2370c using general implicit method
2371      do 200 i=1,2*nnode
2372      sf3(i)=sf3(i)
2373     .+cfk(i)*dtime
2374     .+(beta*cfk(i)+(1.-beta)*pfk(i))*dtime
2375 200  continue
2376c add boundary condition and arrange the system equation
2377      do 100 i=1,nnode
2378c x displacement prescribed
2379      if(fbc(2*i-1).eq.'x fluid velocity prescribed')then
2380      do 120 j=1,2*nnode
2381      sf3(j)=sf3(j)-sf1(j,2*i-1)*fvalue(2*i-1)*ffrac(i)
2382      sf1(2*i-1,j)=0.
2383      sf1(j,2*i-1)=0.
2384 120  continue
2385      sf1(2*i-1,2*i-1)=1.
2386      sf3(2*i-1)=fvalue(2*i-1)*ffrac(i)
2387      end if
2388c y displacement prescribed
2389      if(fbc(2*i).eq.'y fluid velocity prescribed')then
2390      do 130 j=1,2*nnode
2391      sf3(j)=sf3(j)-sf1(j,2*i  )*fvalue(2*i  )*ffrac(i)
2392      sf1(2*i  ,j)=0.
2393      sf1(j,2*i  )=0.
2394 130  continue
2395      sf1(2*i  ,2*i  )=1.
2396      sf3(2*i  )=fvalue(2*i  )*ffrac(i)
2397      end if
2398c x force prescribed
2399      if(fbc(2*i-1).eq.'x fluid force prescribed')
2400     .sf3(2*i-1)=sf3(2*i-1)+fvalue(2*i-1)*ffrac(i)
<<<PAGE 203>>>
2401c y force prescribed
2402      if(fbc(2*i  ).eq.'y fluid force prescribed')
2403     .sf3(2*i  )=sf3(2*i  )+fvalue(2*i  )*ffrac(i)
2404 100  continue
2405      return
2406      end
2407
2408
2409      subroutine fshape(x1,y1,x2,y2,x3,y3,x4,y4,th1,th2,th3,th4,
2410     .            dth1,dth2,dth3,dth4,
2411     .  fdensity1,fdensity2,fdensity3,fdensity4,
2412     .  f1,f2,f3,f4)
2413      implicit double precision (a-h,o-z)
2414      dimension x(4),y(4),xi(0:2),eta(0:2),shapn(4),vjn(2,2),b(3,8),
2415     .        derin(2,4),sn(2,8),fmat1(2,2),fmat2(2,8),fmat4(2),
2416     .        fstrain(3),fstress(3),theta(4),fden(4),ptheta(4),frac(4)
2417      common/f_link/svx(4),svy(4),fvx(4),fvy(4),fin1(8,8),fin2(8),
2418     .            fk(8,8),fk1(8,8),fk2(8,8),fk3(8),fk4(8),fsource(8)
2419      common/fconst/fmode(3,3),viscos,dlambda
2420      data xi   / 0.,-0.57735026,0.57735026/
2421      data eta  / 0.,-0.57735026,0.57735026/
2422      do 10 j=1,8
2423      do 20 i=1,8
2424      fk(i,j)=0.
2425      fk1(i,j)=0.
2426      fk2(i,j)=0.
2427      fin1(i,j)=0.
2428 20   continue
2429      fin2(j)=0.
2430      fk3(j)=0.
2431      fk4(j)=0.
2432      fsource(j)=0.
2433      do 30 k=1,3
2434      b(k,j)=0.
2435 30   continue
2436 10   continue
2437c store the coordinate in the local array
2438      x(1)=x1
2439      y(1)=y1
2440      x(2)=x2
2441      y(2)=y2
2442      x(3)=x3
2443      y(3)=y3
2444      x(4)=x4
2445      y(4)=y4
2446      theta(1)=th1
2447      theta(2)=th2
2448      theta(3)=th3
2449      theta(4)=th4
2450      ptheta(1)=th1-dth1
<<<PAGE 204>>>
2451      ptheta(2)=th2-dth2
2452      ptheta(3)=th3-dth3
2453      ptheta(4)=th4-dth4
2454      fden(1)=fdensity1
2455      fden(2)=fdensity2
2456      fden(3)=fdensity3
2457      fden(4)=fdensity4
2458      frac(1)=f1
2459      frac(2)=f2
2460      frac(3)=f3
2461      frac(4)=f4
2462c determine the pressure terms
2463      call pressure(x,y,ptheta)
2464c summing up gaussian integratin points
2465      do 60 ixi=1,2
2466      do 70 ieta=1,2
2467c define the order of the internal point
2468      if(ixi.eq.1.and.ieta.eq.1)kk=1
2469      if(ixi.eq.2.and.ieta.eq.1)kk=2
2470      if(ixi.eq.2.and.ieta.eq.2)kk=3
2471      if(ixi.eq.1.and.ieta.eq.2)kk=4
2472c define the shape function in an usual way
2473      shapn(1)=(1.-xi(ixi))*(1.-eta(ieta))/4.
2474      shapn(2)=(1.+xi(ixi))*(1.-eta(ieta))/4.
2475      shapn(3)=(1.+xi(ixi))*(1.+eta(ieta))/4.
2476      shapn(4)=(1.-xi(ixi))*(1.+eta(ieta))/4.
2477      thetaint=0.
2478      fdensity=0.
2479      fu=0.
2480      fv=0.
2481      su=0.
2482      sv=0.
2483      fraction=0.
2484      do 40 ie=1,4
2485c interpolating the temperature according to the nodal temperature
2486      thetaint=thetaint+theta(ie)*shapn(ie)
2487      fdensity=fdensity+fden(ie)*shapn(ie)
2488c volume fraction
2489      fraction=fraction+frac(ie)*shapn(ie)
2490c calculating fluid velocity
2491      fu=fu+fvx(ie)*shapn(ie)
2492      fv=fv+fvy(ie)*shapn(ie)
2493c calculating the solid velocity at integrating point
2494      su=su+svx(ie)*shapn(ie)
2495      sv=sv+svy(ie)*shapn(ie)
2496 40   continue
2497c use partial solid velocity as a moving mesh
2498      su=(1.-fraction)*su
2499      sv=(1.-fraction)*sv
2500c the derivatives using usual shape functions  n
<<<PAGE 205>>>
2501      derin(1,1)=-(1.-eta(ieta))/4.
2502      derin(1,2)= (1.-eta(ieta))/4.
2503      derin(1,3)= (1.+eta(ieta))/4.
2504      derin(1,4)=-(1.+eta(ieta))/4.
2505
2506      derin(2,1)=-(1.-xi(ixi))/4.
2507      derin(2,2)=-(1.+xi(ixi))/4.
2508      derin(2,3)= (1.+xi(ixi))/4.
2509      derin(2,4)= (1.-xi(ixi))/4.
2510c initilize the jacobian matrix
2511      do 80 i=1,2
2512      do 90 j=1,2
2513      vjn(i,j)=0.
2514 90   continue
2515 80   continue
2516c define jacobian components
2517      do 100 nn=1,4
2518c jacobian of usual shape functions
2519      vjn(1,1)=vjn(1,1)+derin(1,nn)*x(nn)
2520      vjn(1,2)=vjn(1,2)+derin(1,nn)*y(nn)
2521      vjn(2,1)=vjn(2,1)+derin(2,nn)*x(nn)
2522      vjn(2,2)=vjn(2,2)+derin(2,nn)*y(nn)
2523 100  continue
2524c calculate the jacobian
2525      vjacon=vjn(1,1)*vjn(2,2)-vjn(1,2)*vjn(2,1)
2526c upwind shape functions and usual shape function
2527      dn1x= (derin(1,1)*vjn(2,2)-derin(2,1)*vjn(1,2))/vjacon
2528      dn2x= (derin(1,2)*vjn(2,2)-derin(2,2)*vjn(1,2))/vjacon
2529      dn3x= (derin(1,3)*vjn(2,2)-derin(2,3)*vjn(1,2))/vjacon
2530      dn4x= (derin(1,4)*vjn(2,2)-derin(2,4)*vjn(1,2))/vjacon
2531      dn1y=(-derin(1,1)*vjn(2,1)+derin(2,1)*vjn(1,1))/vjacon
2532      dn2y=(-derin(1,2)*vjn(2,1)+derin(2,2)*vjn(1,1))/vjacon
2533      dn3y=(-derin(1,3)*vjn(2,1)+derin(2,3)*vjn(1,1))/vjacon
2534      dn4y=(-derin(1,4)*vjn(2,1)+derin(2,4)*vjn(1,1))/vjacon
2535c define the matrix b
2536      b(1,1)=dn1x
2537      b(1,3)=dn2x
2538      b(1,5)=dn3x
2539      b(1,7)=dn4x
2540
2541      b(2,2)=dn1y
2542      b(2,4)=dn2y
2543      b(2,6)=dn3y
2544      b(2,8)=dn4y
2545
2546      b(3,1)=dn1y
2547      b(3,2)=dn1x
2548      b(3,3)=dn2y
2549      b(3,4)=dn2x
2550      b(3,5)=dn3y
<<<PAGE 206>>>
2551      b(3,6)=dn3x
2552      b(3,7)=dn4y
2553      b(3,8)=dn4x
2554c define the matrix sn
2555      sn(1,1)=shapn(1)
2556      sn(1,3)=shapn(2)
2557      sn(1,5)=shapn(3)
2558      sn(1,7)=shapn(4)
2559      sn(2,2)=shapn(1)
2560      sn(2,4)=shapn(2)
2561      sn(2,6)=shapn(3)
2562      sn(2,8)=shapn(4)
2563c define the matrix fmat1 on page 6 (2 x 2)
2564      fmat1(1,1)=(dn1x*fvx(1)+dn2x*fvx(2)+dn3x*fvx(3)+dn4x*fvx(4))
2565      fmat1(1,2)=(dn1y*fvx(1)+dn2y*fvx(2)+dn3y*fvx(3)+dn4y*fvx(4))
2566      fmat1(2,1)=(dn1x*fvy(1)+dn2x*fvy(2)+dn3x*fvy(3)+dn4x*fvy(4))
2567      fmat1(2,2)=(dn1y*fvy(1)+dn2y*fvy(2)+dn3y*fvy(3)+dn4y*fvy(4))
2568c determine the matrix fmat4 vx component
2569      fmat4(1)=
2570     .    ((fu-su)*(dn1x*fvx(1)+dn2x*fvx(2)+
2571     .              dn3x*fvx(3)+dn4x*fvx(4))+
2572     .     (fv-sv)*(dn1y*fvx(1)+dn2y*fvx(2)+
2573     .              dn3y*fvx(3)+dn4y*fvx(4)))
2574c determine the matrix fmat4 vy component
2575      fmat4(2)=
2576     .    ((fu-su)*(dn1x*fvy(1)+dn2x*fvy(2)+
2577     .              dn3x*fvy(3)+dn4x*fvy(4))+
2578     .     (fv-sv)*(dn1y*fvy(1)+dn2y*fvy(2)+
2579     .              dn3y*fvy(3)+dn4y*fvy(4)))
2580c define the matrix fmat2 on page 8 (2 x 8)
2581      fmat2(1,1)=(fu-su)*dn1x+(fv-sv)*dn1y
2582      fmat2(1,3)=(fu-su)*dn2x+(fv-sv)*dn2y
2583      fmat2(1,5)=(fu-su)*dn3x+(fv-sv)*dn3y
2584      fmat2(1,7)=(fu-su)*dn4x+(fv-sv)*dn4y
2585      fmat2(2,2)=fmat2(1,1)
2586      fmat2(2,4)=fmat2(1,3)
2587      fmat2(2,6)=fmat2(1,5)
2588      fmat2(2,8)=fmat2(1,7)
2589c determine the strain using previous velocity v^n
2590c (using previous modulus)
2591      fstrain(1)=dn1x*fvx(1)+dn2x*fvx(2)+
2592     .           dn3x*fvx(3)+dn4x*fvx(4)
2593      fstrain(2)=dn1y*fvy(1)+dn2y*fvy(2)+
2594     .           dn3y*fvy(3)+dn4y*fvy(4)
2595      fstrain(3)=dn1y*fvx(1)+dn2y*fvx(2)+
2596     .           dn3y*fvx(3)+dn4y*fvx(4)+
2597     .           dn1x*fvy(1)+dn2x*fvy(2)+
2598     .           dn3x*fvy(3)+dn4x*fvy(4)
2599      fstress(1)=2.*viscos*fstrain(1)
2600      fstress(2)=2.*viscos*fstrain(2)
<<<PAGE 207>>>
2601      fstress(3)=  viscos*fstrain(3)
2602c refresh the modulus
2603      call fmodulus(thetaint)
2604c body force term
2605      do 500 i=1,4
2606      fsource(2*i)=fsource(2*i)-sn(2,2*i)*fdensity*9.81
2607 500  continue
2608c accumulate the submatrix
2609      do 200 i=1,8
2610c inertia term on the right hand side
2611      fin2(i)=fin2(i)+fdensity*(sn(1,i)*fu+sn(2,i)*fv)*vjacon
2612      do 210 j=1,8
2613      do 220 k=1,3
2614      do 230 l=1,3
2615c formulate the submatrix associated with displacement increment
2616c 8 x 8
2617      fk(i,j)=fk(i,j)+b(k,i)*fmode(k,l)*b(l,j)*vjacon
2618 230  continue
2619 220  continue
2620      do 240 k=1,2
2621c inertia term on left hand side
2622      fin1(i,j)=fin1(i,j)+fdensity*sn(k,i)*sn(k,j)*vjacon
2623      do 250 l=1,2
2624      fk1(i,j)=fk1(i,j)+fdensity*sn(k,i)*fmat1(k,l)*sn(l,j)*vjacon
2625 250  continue
2626      fk2(i,j)=fk2(i,j)+fdensity*sn(k,i)*fmat2(k,j)*vjacon
2627 240  continue
2628 210  continue
2629
2630      do 260 k=1,3
2631      fk3(i)=fk3(i)+b(k,i)*fstress(k)*vjacon
2632 260  continue
2633c     do 270 k=1,2
2634c     fk4(i)=fk4(i)+fdensity*sn(k,i)*fmat4(k)*vjacon
2635c 270  continue
2636
2637 200  continue
2638 70   continue
2639 60   continue
2640      return
2641      end
2642
2643
2644      subroutine pressure(x,y,theta)
2645      implicit double precision (a-h,o-z)
2646      dimension x(4),y(4),derin(2,4),b(3,8),pmode(3,3),vjn(2,2),theta(4),
2647     .      u(8)
2648      common/f_link/svx(4),svy(4),fvx(4),fvy(4),fin1(8,8),fin2(8),
2649     .            fk(8,8),fk1(8,8),fk2(8,8),fk3(8),fk4(8),fsource(8)
2650      common/fconst/fmode(3,3),viscos,dlambda
<<<PAGE 208>>>
2651      strainxx=0.
2652      strainyy=0.
2653      thetaint=0.25*(theta(1)+theta(2)+theta(3)+theta(4))
2654      call fmodulus(thetaint)
2655      u(1)=fvx(1)
2656      u(2)=fvy(1)
2657      u(3)=fvx(2)
2658      u(4)=fvy(2)
2659      u(5)=fvx(3)
2660      u(6)=fvy(3)
2661      u(7)=fvx(4)
2662      u(8)=fvy(4)
2663      pmode(1,1)=dlambda
2664      pmode(1,2)=dlambda
2665      pmode(1,3)=0.
2666      pmode(2,1)=dlambda
2667      pmode(2,2)=dlambda
2668      pmode(2,3)=0.
2669      pmode(3,1)=0.
2670      pmode(3,2)=0.
2671      pmode(3,3)=0.
2672c the derivatives using usual shape functions  n
2673      derin(1,1)=-0.25
2674      derin(1,2)= 0.25
2675      derin(1,3)= 0.25
2676      derin(1,4)=-0.25
2677
2678      derin(2,1)=-0.25
2679      derin(2,2)=-0.25
2680      derin(2,3)= 0.25
2681      derin(2,4)= 0.25
2682c initilize the jacobian matrix
2683      do 81 i=1,2
2684      do 91 j=1,2
2685      vjn(i,j)=0.
2686 91   continue
2687 81   continue
2688c define jacobian components
2689      do 101 nn=1,4
2690c jacobian of usual shape functions
2691      vjn(1,1)=vjn(1,1)+derin(1,nn)*x(nn)
2692      vjn(1,2)=vjn(1,2)+derin(1,nn)*y(nn)
2693      vjn(2,1)=vjn(2,1)+derin(2,nn)*x(nn)
2694      vjn(2,2)=vjn(2,2)+derin(2,nn)*y(nn)
2695 101  continue
2696c calculate the jacobian $ bold j$
2697      vjacon=vjn(1,1)*vjn(2,2)-vjn(1,2)*vjn(2,1)
2698c derivatives
2699      dn1x= (derin(1,1)*vjn(2,2)-derin(2,1)*vjn(1,2))/vjacon
2700      dn2x= (derin(1,2)*vjn(2,2)-derin(2,2)*vjn(1,2))/vjacon
<<<PAGE 209>>>
2701      dn3x= (derin(1,3)*vjn(2,2)-derin(2,3)*vjn(1,2))/vjacon
2702      dn4x= (derin(1,4)*vjn(2,2)-derin(2,4)*vjn(1,2))/vjacon
2703      dn1y=(-derin(1,1)*vjn(2,1)+derin(2,1)*vjn(1,1))/vjacon
2704      dn2y=(-derin(1,2)*vjn(2,1)+derin(2,2)*vjn(1,1))/vjacon
2705      dn3y=(-derin(1,3)*vjn(2,1)+derin(2,3)*vjn(1,1))/vjacon
2706      dn4y=(-derin(1,4)*vjn(2,1)+derin(2,4)*vjn(1,1))/vjacon
2707c define the matrix b
2708      b(1,1)=dn1x
2709      b(1,3)=dn2x
2710      b(1,5)=dn3x
2711      b(1,7)=dn4x
2712
2713      b(2,2)=dn1y
2714      b(2,4)=dn2y
2715      b(2,6)=dn3y
2716      b(2,8)=dn4y
2717
2718      b(3,1)=dn1y
2719      b(3,2)=dn1x
2720      b(3,3)=dn2y
2721      b(3,4)=dn2x
2722      b(3,5)=dn3y
2723      b(3,6)=dn3x
2724      b(3,7)=dn4y
2725      b(3,8)=dn4x
2726c accumulate the submatrix
2727      do 200 i=1,8
2728      do 210 j=1,8
2729      do 220 k=1,3
2730      do 230 l=1,3
2731c formulate the submatrix associated with displacement increment
2732c 8 x 8
2733      fk(i,j)=fk(i,j)+b(k,i)*pmode(k,l)*b(l,j)*vjacon
2734 230  continue
2735 220  continue
2736 210  continue
2737      strainxx=strainxx+b(1,i)*u(i)
2738      strainyy=strainyy+b(2,i)*u(i)
2739 200  continue
2740c previous pressure formulation
2741      p=-dlambda*(strainxx+strainyy)*vjacon
2742      do 240 i=1,8
2743      fk3(i)=fk3(i)+(b(1,i)+b(2,i))*p
2744 240  continue
2745      return
2746      end
2747
2748
2749      subroutine ftension(x1,y1,x2,y2,t1,t2,f1,f2)
2750      implicit double precision (a-h,o-z)
<<<PAGE 210>>>
2751      dimension xi(0:2),shapn(2)
2752      common/ftension/ften(2)
2753c surface tension coefficient kg/(sec^2 K)  (pa/s)
2754      data cften/-0.49e-03/
2755      data xi/ 0.,-0.57735026,0.57735026/
2756      ften(1)=0.
2757      ften(2)=0.
2758      slope=(t2-t1)/(x2-x1)
2759      vjacon=abs(x1-x2)/2.
2760      const=slope*cften*vjacon
2761c     const=(t1+t2)/2.*vjacon
2762      do 10 ixi=1,2
2763      shapn(1)=0.5*(1.-xi(ixi))
2764      shapn(2)=0.5*(1.+xi(ixi))
2765      ften(1)=ften(1)+shapn(1)*const
2766      ften(2)=ften(2)+shapn(2)*const
2767 10   continue
2768      return
2769      end
2770
2771
2772
2773      subroutine fmodulus(theta0)
2774      implicit double precision (a-h,o-z)
2775      character*50 id,tpath,eppath,cctpath,coupath,pcase,matpath,nrun,
2776     .         nvid,pnvid,cname,epcase
2777      common/path/id,tpath,eppath,cctpath,coupath,pcase,matpath,nrun,
2778     .         nvid,pnvid,cname,epcase
2779      common/t/ne,inode,stemp,ftemp
2780      common/fconst/fmode(3,3),viscos,dlambda
2781c unit (pa )
2782      stemp0=stemp
2783      theta=theta0-273.
2784      viscos0=0.3699e-03
2785      dlambda=1.0000000000e10
2786      viscos=viscos0*exp(41.4e03/(8.3144*(theta)))
2787      if(matpath.eq.'constant')viscos=viscos0
2788      if(theta.le.stemp0)viscos=0.66666e10
2789      fmode(1,1)=2.*viscos
2790      fmode(1,2)=0.
2791      fmode(2,1)=0.
2792      fmode(2,2)=2.*viscos
2793      fmode(3,3)=viscos
2794      return
2795      end
2796
2797
2798      subroutine sreform
2799      implicit double precision (a-h,o-z)
2800      parameter(nmax=225,nemax=196,nbmax=60)
<<<PAGE 211>>>
2801      character*50 id,tpath,eppath,cctpath,coupath,pcase,matpath,nrun,
2802     .         nvid,pnvid,cname,epcase
2803      common/path/id,tpath,eppath,cctpath,coupath,pcase,matpath,nrun,
2804     .         nvid,pnvid,cname,epcase
2805      common/shape/xcod(nmax),ycod(nmax),iel(nemax,4)
2806      common/geometry/nnode,nelem,time,dtime,beta,nbc,nbcq,nbct,ierr
2807      common/temperature/theta(nmax),gtheta(nmax),ptheta(nmax),
2808     .            dtheta(nmax),ptk3(nmax),tk3(nmax)
2809      common/phase/strnph(nmax),pstrnph(nmax),dstrnph(nmax),dvf(nmax),
2810     .         va(nmax),vb(nmax),vf(nmax),vp(nmax),vm(nmax),tmax(nmax)
2811      common/sconst/emode(3,3),rmu,rlambda,e,poisson,bulk,expcof
2812      common/solid/su(2*nmax),du(2*nmax),psu(2*nmax)
2813      common/volume/sfrac(nmax),ffrac(nmax),sdensity(nmax),fdensity(nmax)
2814      common/s_stress/ssigmxx(nemax,4),ssigmyy(nemax,4),
2815     .            ssigmxy(nemax,4),ssigmzz(nemax,4)
2816      common/s_strain/dstrnxx(nemax,4),dstrnyy(nemax,4),
2817     .            dstrnxy(nemax,4),dstrnzz(nemax,4),
2818     .            dstrnexx(nemax,4),dstrneyy(nemax,4),
2819     .            dstrnexy(nemax,4),dstrnezz(nemax,4),
2820     .            dstrnpxx(nemax,4),dstrnpyy(nemax,4),
2821     .            dstrnpxy(nemax,4),dstrnpzz(nemax,4),pwork(nemax,4)
2822      common/tstrain/tstrnexx(nemax,4),tstrneyy(nemax,4),
2823     .            tstrnexy(nemax,4),tstrnezz(nemax,4),
2824     .            tstrnpxx(nemax,4),tstrnpyy(nemax,4),
2825     .            tstrnpxy(nemax,4),tstrnpzz(nemax,4),
2826     .            tstrnxx(nemax,4),tstrnyy(nemax,4),
2827     .            tstrnxy(nemax,4),
2828     .            p_zone(nemax,4)
2829      common/back/omegaxx(nemax,4),omegayy(nemax,4),
2830     .            omegaxy(nemax,4),omegazz(nemax,4)
2831      common/t/ne,inode,stemp,ftemp
2832      expcof=1.17e-05
2833c calculate the incremental total strains for every element
2834      do 40 ne=1,nelem
2835c calculating the parameters for every integrating point
2836      do 50 inode=1,4
2837      dstrnpxx(ne,inode)=0.
2838      dstrnpyy(ne,inode)=0.
2839      dstrnpxy(ne,inode)=0.
2840      dstrnpzz(ne,inode)=0.
2841      p_zone(ne,inode)=0.
2842      devitxx=0.
2843      devityy=0.
2844      devitxy=0.
2845      devitzz=0.
2846c interpolating the solid volume fraction
2847      volumein=shape(inode,xcod(iel(ne,1)),ycod(iel(ne,1)),
2848     .                 xcod(iel(ne,2)),ycod(iel(ne,2)),
2849     .                 xcod(iel(ne,3)),ycod(iel(ne,3)),
2850     .                 xcod(iel(ne,4)),ycod(iel(ne,4)),
<<<PAGE 212>>>
2851     .                 sfrac(iel(ne,1)),sfrac(iel(ne,2)),
2852     .                 sfrac(iel(ne,3)),sfrac(iel(ne,4)))
2853c store previous total strain
2854      pstrnxx=tstrnxx(ne,inode)
2855      pstrnyy=tstrnyy(ne,inode)
2856      pstrnxy=tstrnxy(ne,inode)
2857      call evalue(inode,xcod(iel(ne,1)),ycod(iel(ne,1)),
2858     .                 xcod(iel(ne,2)),ycod(iel(ne,2)),
2859     .                 xcod(iel(ne,3)),ycod(iel(ne,3)),
2860     .                 xcod(iel(ne,4)),ycod(iel(ne,4)),
2861     .            su(2*iel(ne,1)-1),su(2*iel(ne,1)),
2862     .            su(2*iel(ne,2)-1),su(2*iel(ne,2)),
2863     .            su(2*iel(ne,3)-1),su(2*iel(ne,3)),
2864     .            su(2*iel(ne,4)-1),su(2*iel(ne,4)),
2865     .            tstrnxx(ne,inode),tstrnyy(ne,inode),
2866     .            tstrnxy(ne,inode))
2867c calculating the parameters for every integrating point
2868c evaluate the incremental total strains on the integrating points
2869c everytime determine one point
2870c 4*ne-3 = xx component
2871c 4*ne-2 = yy component
2872c 4*ne-1 = xy component
2873c 4*ne   = zz component
2874c ordering the number of the component
2875c inode=four node no.
2876c
2877c  4-----3
2878c  |     |
2879c  |     |
2880c  1-----2
2881c
2882c calculating the temperature on the integrating point
2883      thetaint=shape(inode,xcod(iel(ne,1)),ycod(iel(ne,1)),
2884     .                 xcod(iel(ne,2)),ycod(iel(ne,2)),
2885     .                 xcod(iel(ne,3)),ycod(iel(ne,3)),
2886     .                 xcod(iel(ne,4)),ycod(iel(ne,4)),
2887     .                 theta(iel(ne,1)),theta(iel(ne,2)),
2888     .                 theta(iel(ne,3)),theta(iel(ne,4)))
2889      dthetain=shape(inode,xcod(iel(ne,1)),ycod(iel(ne,1)),
2890     .                 xcod(iel(ne,2)),ycod(iel(ne,2)),
2891     .                 xcod(iel(ne,3)),ycod(iel(ne,3)),
2892     .                 xcod(iel(ne,4)),ycod(iel(ne,4)),
2893     .                 dtheta(iel(ne,1)),dtheta(iel(ne,2)),
2894     .                 dtheta(iel(ne,3)),dtheta(iel(ne,4)))
2895c calculating the incremental thermal strains
2896c#######
2897      dstrnth0=expcof*dthetain
2898c     dstrnth0=0.
2899c calculating the incremental phase transformation strains
2900      if(cctpath.eq.'phase')then
<<<PAGE 213>>>
2901      dphase0=volumein*shape(inode,
2902     .                 xcod(iel(ne,1)),ycod(iel(ne,1)),
2903     .                 xcod(iel(ne,2)),ycod(iel(ne,2)),
2904     .                 xcod(iel(ne,3)),ycod(iel(ne,3)),
2905     .                 xcod(iel(ne,4)),ycod(iel(ne,4)),
2906     .                 dstrnph(iel(ne,1)),dstrnph(iel(ne,2)),
2907     .                 dstrnph(iel(ne,3)),dstrnph(iel(ne,4)))
2908      end if
2909      if(cctpath.eq.'no phase')then
2910      dphase0=0
2911      end if
2912c interpolating x and y
2913c check for inhomogeneous problem
2914c     xx=shape(inode,xcod(iel(ne,1)),ycod(iel(ne,1)),
2915c    .                 xcod(iel(ne,2)),ycod(iel(ne,2)),
2916c    .                 xcod(iel(ne,3)),ycod(iel(ne,3)),
2917c    .                 xcod(iel(ne,4)),ycod(iel(ne,4)),
2918c    .                 xcod(iel(ne,1)),xcod(iel(ne,2)),
2919c    .                 xcod(iel(ne,3)),xcod(iel(ne,4)))
2920c     yy=shape(inode,xcod(iel(ne,1)),ycod(iel(ne,1)),
2921c    .                 xcod(iel(ne,2)),ycod(iel(ne,2)),
2922c    .                 xcod(iel(ne,3)),ycod(iel(ne,3)),
2923c    .                 xcod(iel(ne,4)),ycod(iel(ne,4)),
2924c    .                 ycod(iel(ne,1)),ycod(iel(ne,2)),
2925c    .                 ycod(iel(ne,3)),ycod(iel(ne,4)))
2926      call smodulus(thetaint,xx,yy)
2927      if(pcase.eq.'plane strain')then
2928      dstrnth=dstrnth0*(1.+poisson)
2929      strnth=expcof*(thetaint-300.)*(1.+poisson)
2930      dphase =dphase0*(1.+poisson)
2931c check for inhomogeneous problem
2932c 0.044*0.15=6.6e-03
2933c     r=sqrt(xx*xx+yy*yy)
2934c     if(r.le.1.e-02)then
2935c     dphase0=6.6e-03
2936c     dphase=dphase0*(1.+poisson)
2937c     end if
2938      end if
2939c determine the total strain increments***************
2940      dstrnxx(ne,inode)=tstrnxx(ne,inode)-pstrnxx
2941      dstrnyy(ne,inode)=tstrnyy(ne,inode)-pstrnyy
2942      dstrnxy(ne,inode)=tstrnxy(ne,inode)-pstrnxy
2943c determine the volumeric strain rate
2944      vdep=0.3333333333*(
2945     .dstrnxx(ne,inode)+dstrnyy(ne,inode)+dstrnzz(ne,inode))
2946c determine the deviatoric strain rate
2947      ddepxx=(dstrnxx(ne,inode)-vdep)/dtime
2948      ddepyy=(dstrnyy(ne,inode)-vdep)/dtime
2949      ddepxy=(dstrnxy(ne,inode)     )/dtime
2950      ddepzz=(dstrnzz(ne,inode)-vdep)/dtime
<<<PAGE 214>>>
2951c determine the effective deviatoric strain rate D2
2952      dotep=sqrt(0.6666666666*
2953     .(ddepxx*ddepxx+ddepyy*ddepyy+ddepzz*ddepzz+2.*ddepxy*ddepxy))
2954c if thermoelastic only, do not go to unified subroutine
2955c if the effective deviatoric strain rate is too small,no plastic occurs
2956      if(eppath.eq.'thermoelastic'.or.dotep.le.1.e-30)then
2957c if only elastic not plastic zone
2958      p_zone(ne,inode)=0.
2959c determine the elastic strain component
2960c (only used for couple thermal eq.)
2961      dstrnexx(ne,inode)=dstrnxx(ne,inode)-dstrnth0-dphase0
2962      dstrneyy(ne,inode)=dstrnyy(ne,inode)-dstrnth0-dphase0
2963      dstrnexy(ne,inode)=dstrnxy(ne,inode)
2964      dstrnezz(ne,inode)=dstrnzz(ne,inode)-dstrnth0-dphase0
2965c two dimensional strain/stress relation "dep" doesn't mean elastic strain
2966      depxx=dstrnxx(ne,inode)-dstrnth-dphase
2967      depyy=dstrnyy(ne,inode)-dstrnth-dphase
2968      depxy=dstrnxy(ne,inode)
2969c component of stress
2970      ssigmxx(ne,inode)=ssigmxx(ne,inode)+emode(1,1)*depxx+
2971     .                        emode(1,2)*depyy
2972      ssigmyy(ne,inode)=ssigmyy(ne,inode)+emode(2,1)*depxx+
2973     .                        emode(2,2)*depyy
2974      ssigmxy(ne,inode)=ssigmxy(ne,inode)+emode(3,3)*depxy*2.
2975      if(pcase.eq.'plane strain')
2976     .ssigmzz(ne,inode)=ssigmzz(ne,inode)+poisson*
2977     . ((emode(1,1)+emode(2,1))*depxx+(emode(1,2)+emode(2,2))*depyy)-
2978     . e*(dstrnth0+dphase0)
2979      end if
2980c if thermoviscoplastic state, enter unified theory
2981      if(eppath.eq.'thermoviscoplastic'.and.dotep.gt.1.e-30)then
2982c substract dilatation strain (a)
2983      dstrnt1=dstrnxx(ne,inode)-dstrnth0-dphase0
2984      dstrnt2=dstrnyy(ne,inode)-dstrnth0-dphase0
2985      dstrnt3=dstrnxy(ne,inode)
2986      dstrnt4=dstrnzz(ne,inode)-dstrnth0-dphase0
2987      if(volumein.le.1.e-02.or.
2988     .(dmax1(abs(dstrnt1),abs(dstrnt2),
2989     .      abs(dstrnt3),abs(dstrnt4)))/dtime.ge.1.)then
2990      vstrain=0.3333333333*(
2991     .   tstrnxx(ne,inode)+tstrnyy(ne,inode))
2992      tstrnpxx(ne,inode)=tstrnxx(ne,inode)-vstrain
2993      tstrnpyy(ne,inode)=tstrnyy(ne,inode)-vstrain
2994      tstrnpxy(ne,inode)=tstrnxy(ne,inode)
2995      tstrnpzz(ne,inode)=                 -vstrain
2996      tstrnexx(ne,inode)=
2997     .    tstrnxx(ne,inode)-tstrnpxx(ne,inode)-expcof*(thetaint-300.)
2998      tstrneyy(ne,inode)=
2999     .    tstrnyy(ne,inode)-tstrnpyy(ne,inode)-expcof*(thetaint-300.)
3000      tstrnexy(ne,inode)=
<<<PAGE 215>>>
3001     .    tstrnxy(ne,inode)-tstrnpxy(ne,inode)
3002      tstrnezz(ne,inode)=
3003     .    -tstrnpzz(ne,inode)-expcof*(thetaint-300.)
3004      vestrain=(
3005     .    tstrnexx(ne,inode)+tstrneyy(ne,inode)+tstrnezz(ne,inode))
3006      ssigmxx(ne,inode)=2.*rmu*tstrnexx(ne,inode)+rlambda*vestrain
3007      ssigmyy(ne,inode)=2.*rmu*tstrneyy(ne,inode)+rlambda*vestrain
3008      ssigmxy(ne,inode)=2.*rmu*tstrnexy(ne,inode)
3009      ssigmzz(ne,inode)=2.*rmu*tstrnezz(ne,inode)+rlambda*vestrain
3010      go to 50
3011      else
3012      call unified(pwork(ne,inode),thetaint,dtime,time-dtime,
3013     .            dstrnt1,dstrnt2,dstrnt3,dstrnt4,
3014     .            dstrnpxx(ne,inode),dstrnpyy(ne,inode),
3015     .            dstrnpxy(ne,inode),dstrnpzz(ne,inode),
3016     .             ssigmxx(ne,inode), ssigmyy(ne,inode),
3017     .             ssigmxy(ne,inode), ssigmzz(ne,inode),
3018     .             omegaxx(ne,inode), omegayy(ne,inode),
3019     .             omegaxy(ne,inode), omegazz(ne,inode))
3020c determine the elastic strain increment (a)
3021      dstrnexx(ne,inode)=dstrnt1-dstrnpxx(ne,inode)
3022      dstrneyy(ne,inode)=dstrnt2-dstrnpyy(ne,inode)
3023      dstrnexy(ne,inode)=dstrnt3-dstrnpxy(ne,inode)
3024      dstrnezz(ne,inode)=dstrnt4-dstrnpzz(ne,inode)
3025c accumulate the total elastic strain and plastic strain
3026      tstrnexx(ne,inode)=tstrnexx(ne,inode)+dstrnexx(ne,inode)
3027      tstrneyy(ne,inode)=tstrneyy(ne,inode)+dstrneyy(ne,inode)
3028      tstrnexy(ne,inode)=tstrnexy(ne,inode)+dstrnexy(ne,inode)
3029      tstrnezz(ne,inode)=tstrnezz(ne,inode)+dstrnezz(ne,inode)
3030c plastic increment strain rate
3031      dotvp=sqrt(0.666666666*(dstrnpxx(ne,inode)*dstrnpxx(ne,inode)+
3032     .    dstrnpyy(ne,inode)*dstrnpyy(ne,inode)+
3033     . 2.*dstrnpxy(ne,inode)*dstrnpxy(ne,inode)+
3034     .    dstrnpzz(ne,inode)*dstrnpzz(ne,inode)))/dtime
3035c total plastic strain
3036      tstrnpxx(ne,inode)=tstrnpxx(ne,inode)+dstrnpxx(ne,inode)
3037      tstrnpyy(ne,inode)=tstrnpyy(ne,inode)+dstrnpyy(ne,inode)
3038      tstrnpxy(ne,inode)=tstrnpxy(ne,inode)+dstrnpxy(ne,inode)
3039      tstrnpzz(ne,inode)=tstrnpzz(ne,inode)+dstrnpzz(ne,inode)
3040c effective plastic strain
3041      efstrnp=sqrt(0.6666666666*(tstrnpxx(ne,inode)*tstrnpxx(ne,inode)+
3042     .    tstrnpyy(ne,inode)*tstrnpyy(ne,inode)+
3043     . 2.*tstrnpxy(ne,inode)*tstrnpxy(ne,inode)+
3044     .    tstrnpzz(ne,inode)*tstrnpzz(ne,inode)))
3045c plastic strain + elastic strain
3046      strnepxx=tstrnexx(ne,inode)+tstrnpxx(ne,inode)
3047      strnepyy=tstrneyy(ne,inode)+tstrnpyy(ne,inode)
3048      strnepxy=tstrnexy(ne,inode)+tstrnpxy(ne,inode)
3049      strnepzz=tstrnezz(ne,inode)+tstrnpzz(ne,inode)
3050c effective plastic strain + elastic strain
<<<PAGE 216>>>
3051      efstrnep=sqrt(0.6666666666*(strnepxx*strnepxx+
3052     .    strnepyy*strnepyy+2.*strnepxy*strnepxy+
3053     .    strnepzz*strnepzz))
3054c effective elastic strain
3055      vstrain=0.3333333333*(tstrnexx(ne,inode)+tstrneyy(ne,inode)+
3056     .                 tstrnezz(ne,inode))
3057      etstrnexx=tstrnexx(ne,inode)-vstrain
3058      etstrneyy=tstrneyy(ne,inode)-vstrain
3059      etstrnexy=tstrnexy(ne,inode)
3060      etstrnezz=tstrnezz(ne,inode)-vstrain
3061      efstrne=sqrt(0.6666666666*(etstrnexx*etstrnexx+
3062     .                    etstrneyy*etstrneyy+
3063     .                 2.*etstrnexy*etstrnexy+
3064     .                    etstrnezz*etstrnezz))
3065      p_zone(ne,inode)=efstrnp/(efstrnp+efstrne)
3066c%%%%%%%%%%%%%%%above for test
3067      end if
3068      end if
3069 50   continue
3070 40   continue
3071      return
3072      end
3073
3074
3075
3076
3077c file const.f
3078      subroutine unified(cpwork,theta,dt0,time0,
3079     .            dstrnt1,dstrnt2,dstrnt3,dstrnt4,
3080     .            dstrnp1,dstrnp2,dstrnp3,dstrnp4,
3081     .            psigma1,psigma2,psigma3,psigma4,
3082     .            omega1 , omega2, omega3, omega4)
3083      implicit double precision (a-h,o-z)
3084      dimension dotstrnt(4),dstrne(4),dstrnp(4),psigma(4),dsigma(4),
3085     .      pdevit(4),dst(4)
3086      character*50 id,tpath,eppath,cctpath,coupath,pcase,matpath,nrun,
3087     .         nvid,pnvid,cname,epcase
3088      common/new_guess/guessvp(4),dstrainp(4),csigma(4),
3089     .         cdevit(4),dt,omega(4),pomega(4)
3090      common/path/id,tpath,eppath,cctpath,coupath,pcase,matpath,nrun,
3091     .         nvid,pnvid,cname,epcase
3092      common/sconst/emode(3,3),rmu,rlambda,e,poisson,bulk,expcof
3093      common/t/ne,inode,stemp,ftemp
3094      character*20 pass
3095      start=cputime(0.0)
3096c determine the elastic and material constants first
3097      call smodulus(theta,0.,0.)
3098      call cbodner(theta)
3099      call cwalker(theta)
3100c set up the min and max iteration time
<<<PAGE 217>>>
3101      minit=2
3102      maxit=4
3103      iterate=0
3104      ireset=0
3105c set up the allowance
3106      eps=1.e-03
3107c store the current stress component
3108      psigma(1)=psigma1
3109      psigma(2)=psigma2
3110      psigma(3)=psigma3
3111      psigma(4)=psigma4
3112c initialize csigma
3113      csigma(1)=0.
3114      csigma(2)=0.
3115      csigma(3)=0.
3116      csigma(4)=0.
3117c replace the back stress
3118      pomega(1)=omega1
3119      pomega(2)=omega2
3120      pomega(3)=omega3
3121      pomega(4)=omega4
3122c store the current plastic work
3123      ppwork=cpwork
3124c set the constant total strain rates
3125      dotstrnt(1)=dstrnt1/dt0
3126      dotstrnt(2)=dstrnt2/dt0
3127      dotstrnt(3)=dstrnt3/dt0
3128      dotstrnt(4)=dstrnt4/dt0
3129c initlalize the local time increment
3130c according to our experience the (time increment)*(strain rate)~
3131c 0.001~0.005
3132c find the largest strain rate
3133      d1=abs(dotstrnt(1))
3134      d2=abs(dotstrnt(2))
3135      d3=abs(dotstrnt(3))
3136      d4=abs(dotstrnt(4))
3137      dotmax=dmax1(d1,d2,d3,d4)
3138c if the max strain rate is still too small don't even bother it
3139      if(abs(dotmax).le.1.e-10)go to 50
3140c assume the proper time increment
3141      dt=0.000001/abs(dotmax)
3142c if the proper time increment is larger than dt0/3., use dt0/3.
3143      if(dt.ge.dt0)dt=dt0
3144c initialize the total time increment for checking
3145      dtime=0.
3146      time=time0
3147c calculating the preious volumetric stress
3148      vstress=0.3333333333*(psigma(1)+psigma(2)+psigma(4))
3149c calculating the previous deviatoric stress
3150      pdevit(1)=psigma(1)-vstress
<<<PAGE 218>>>
3151      pdevit(2)=psigma(2)-vstress
3152      pdevit(3)=psigma(3)
3153      pdevit(4)=psigma(4)-vstress
3154c initialize the guessing incremental viscoplastic strains
3155c constraint (2)
3156      do 100 i=1,4
3157c     guessvp(i)=ssign(pdevit(i))*1.e-05
3158      guessvp(i)=dstrnp(i)*dt/dt0
3159      dstrnp(i)=0.
3160 100  continue
3161c calculating the incremental elastic strains
3162 20   do 110 i=1,4
3163      dstrne(i)=dotstrnt(i)*dt-guessvp(i)
3164 110  continue
3165c calculating the incremental stresses
3166      vstrain=dstrne(1)+dstrne(2)+dstrne(4)
3167      dsigma(1)=2.*rmu*dstrne(1)+rlambda*vstrain
3168      dsigma(2)=2.*rmu*dstrne(2)+rlambda*vstrain
3169      dsigma(3)=2.*rmu*dstrne(3)
3170c plane strain
3171      if(pcase.eq.'plane strain')
3172     .dsigma(4)=2.*rmu*dstrne(4)+rlambda*vstrain
3173c plane stress
3174      if(pcase.eq.'plane stress')
3175     .dsigma(4)=0.
3176c accumulating the incremental stress to the total stress
3177      do 120 i=1,4
3178      csigma(i)=psigma(i)+dsigma(i)
3179 120  continue
3180c calculating the volumetric stress
3181      vstress=0.3333333333*(csigma(1)+csigma(2)+csigma(4))
3182c calculate the deviatoric stresses
3183      cdevit(1)=csigma(1)-vstress
3184      cdevit(2)=csigma(2)-vstress
3185      cdevit(3)=csigma(3)
3186      cdevit(4)=csigma(4)-vstress
3187c calculate the efficitive stress effstrs
3188      if(epcase.eq.'bodner')call bodner(cpwork,ppwork)
3189c      if(epcase.eq.'walker')call walker2
3190      if(epcase.eq.'walker')call walker
3191c checking the convergence
3192c if all component are converge, move to next iteration
3193c set up some limit values to avoid the divergence if one of the
3194c dstraint is zero
3195      error=0.
3196      do 130 i=1,4
3197      dst(i)=guessvp(i)
3198      if(abs(guessvp(i)).le.1.e-30)dst(i)=1.
3199      error=error+((dstrainp(i)-guessvp(i))*(dstrainp(i)-guessvp(i))/
3200     .            (dst(i)*dst(i)))
<<<PAGE 219>>>
3201 130  continue
3202      if(error.lt.eps)then
3203c if convergent, sum up the time increment
3204      dtime=dtime+dt
3205      time=time+dt
3206c check the elastic strains
3207c reset the guessing value by calculating value and recalculate
3208c constraint (2)
3209      do 140 i=1,4
3210      guessvp(i)=dstrainp(i)
3211c acculutating the total incremental viscoplastic strains
3212      dstrnp(i)=dstrnp(i)+dstrainp(i)
3213c replace the back stress
3214      pomega(i)=omega(i)
3215c replace the previous stress by current stress
3216      psigma(i)=csigma(i)
3217 140  continue
3218c replace the plastic work
3219      ppwork=cpwork
3220c if convergent fast, double the time increment
3221c accumulate the current interation values
3222      if(iterate.le.minit)then
3223      pass='converge fast'
3224c     print*,'pass ',pass
3225      dt=2.*dt
3226      end if
3227      if(iterate.gt.minit)then
3228      pass='converge'
3229c     print*,'pass ',pass
3230      end if
3231      if(abs(dtime-dt0).le.1.e-10)go to 50
3232c check if the next time increment exceeds the dt0
3233      if((dtime+dt).gt.dt0)dt=dt0-dtime
3234      iterate=0
3235      go to 20
3236c if not converge, then jump to this point
3237      else
3238c if not converge check if the max. iteration time is reached
3239c if not reset the guessing values by calculated values
3240c and calculate again
3241      if(iterate.le.maxit)then
3242      pass='not converge yet'
3243c     print*,'pass ',pass
3244c reset the guessing value by calculating value and recalculate
3245c constraint (2)
3246      do 150 i=1,4
3247      guessvp(i)=dstrainp(i)
3248 150  continue
3249      iterate=iterate+1
3250      go to 20
<<<PAGE 220>>>
3251      end if
3252c if the max. iteration time is reached, reset the value and cut the
3253c time increment
3254      if(iterate.gt.maxit)then
3255      pass='reset'
3256      stop=cputime(0.0)
3257      if((stop-start).ge.5*60.)then
3258      open(41,file='unified.out')
3259      print*,'the unified subroutine doesnt converge'
3260      write(41,*)ne,inode,stemp,theta,ftemp
3261      write(41,41)dotstrnt(1),dotstrnt(2),dotstrnt(3),dotstrnt(4)
3262      write(41,41)psigma(1),psigma(2),psigma(3),psigma(4)
3263      write(41,41)guessvp(1),guessvp(2),guessvp(3),guessvp(4)
3264      write(41,41)ireset,dtime,dt,time,ppwork
3265 41   format(e10.4,3(',',e10.4))
3266      close(41)
3267      stop
3268      end if
3269c     print*,'pass ',pass
3270      dt=dt/2.
3271      ireset=ireset+1
3272      iterate=0
3273c restart guessing the incremental viscoplastic strains
3274c calculating the preious volumetric stress
3275      vstress=0.3333333333*(psigma(1)+psigma(2)+psigma(4))
3276c calculating the previous deviatoric stress
3277      pdevit(1)=psigma(1)-vstress
3278      pdevit(2)=psigma(2)-vstress
3279      pdevit(3)=psigma(3)
3280      pdevit(4)=psigma(4)-vstress
3281c initialize the guessing incremental viscoplastic strains
3282      do 160 i=1,4
3283      guessvp(i)=ssign(pdevit(i))*1.e-5
3284 160  continue
3285      end if
3286      go to 20
3287      end if
3288 50   dstrnp1=dstrnp(1)
3289      dstrnp2=dstrnp(2)
3290      dstrnp3=dstrnp(3)
3291      dstrnp4=dstrnp(4)
3292      psigma1=psigma(1)
3293      psigma2=psigma(2)
3294      psigma3=psigma(3)
3295      psigma4=psigma(4)
3296      omega1=omega(1)
3297      omega2=omega(2)
3298      omega3=omega(3)
3299      omega4=omega(4)
3300      return
