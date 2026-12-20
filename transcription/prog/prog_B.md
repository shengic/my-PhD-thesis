<<<PAGE 177>>>
1101     vb=0.
1102     vm=0.
1103c*****************************************************
1104     x=xbar(timef,thetaf/theta0)
1105c ************finding the primary roots of a100,a90,a50,a10,a00
1106c finding the intersection for a100
1107     xi=log(0.1)
1108     xf=log(2000.)
1109     call troot(a100,ccurve,xi,xf,a100x,rstatus)
1110c finding the intection for a90
1111     xi=log(0.1)
1112     xf=log(2000.)
1113     call troot(a90,ccurve,xi,xf,a90x,rstatus)
1114c finding the intection for a50
1115     xi=log(0.1)
1116     xf=log(2000.)
1117     call troot(a50,ccurve,xi,xf,a50x,rstatus)
1118c finding the intection for a10
1119     xi=log(0.1)
1120     xf=log(2000.)
1121     call troot(a10,ccurve,xi,xf,a10x,rstatus)
1122c finding the intection for a00
1123     xi=log(0.1)
1124     xf=log(2000.)
1125     call troot(a00,ccurve,xi,xf,a00x,rstatus)
1126c finding the volume fraction for aus vx
1127     a100y=a100(a100x)
1128     a90y=a90(a90x)
1129     a50y=a50(a50x)
1130     a10y=a10(a10x)
1131     a00y=a00(a00x)
1132c finding the volume fraction been transformed
1133     call findvx(a100x,a90x,a50x,a10x,a00x,
1134    .         a100y,a90y,a50y,a10y,a00y,x,vx,theta)
1135c vx represents the volume fraction Austensite been transformed
1136c initialize all volume fraction
1137     va=0.
1138     vf=0.
1139     vp=0.
1140     vb=0.
1141     vm=0.
1142c checking the locating area
1143c*****************************************************
1144c full Austensite area (a area)
1145c*****************************************************
1146     if(a100(x).lt.theta)then
1147     area='a area'
1148     va=1.
1149     go to 100
1150     end if
<<<PAGE 178>>>
1151c*****************************************************
1152c pure Ferrite area checking
1153c*****************************************************
1154     if(a100(x).gt.theta.and.fp(x).lt.theta.
1155    .and.bfp(x).lt.theta)then
1156     area='f area'
1157     va=1.-vx
1158     vf=vx
1159     go to 100
1160     end if
1161c*****************************************************
1162c pure Pearlite area checking
1163c*****************************************************
1164     if(fp(x).gt.theta.and.a00(x).lt.theta.and.
1165    .  bfp(x).lt.theta)then
1166     area='p area'
1167c finding interection between curve and fp
1168     xi=log(0.7)
1169     xf=log(2000.)
1170     call troot(fp,ccurve,xi,xf,xfp,rstatus)
1171     thetafp=fp(xfp)
1172c xbar and theta on the intersection saturation value of fearlite
1173     ttime=(thetafp-theta0)/crate
1174c saturation volume fraction of fearlite
1175     va=1.-vx
1176     vf=1.-exp(-thetafp**power(1)*ttime**power(2))
1177     vp=vx-vf
1178     go to 100
1179     end if
1180c*****************************************************
1181c Bainite area checking
1182c*****************************************************
1183     if(a100(x).gt.theta.and.bfp(x).gt.theta.and.
1184    .   bm(x).lt.theta.and.a00(x).lt.theta)then
1185     area='b area'
1186c finding interection between curve and fp
1187     xi=log(0.7)
1188     xf=log(2000.)
1189     call troot(fp,ccurve,xi,xf,xfp,rstatus)
1190     if(rstatus.eq.'no root')then
1191     vfp=0.
1192     else
1193     thetafp=fp(xfp)
1194     ttime=(thetafp-theta0)/crate
1195c the volume fraction at the intersection of fp curve
1196     vfp=1.-exp(-thetafp**power(1)*ttime**power(2))
1197     end if
1198c finding intersection between curve and bfp
1199     xi=log(0.23)
1200     xf=log(6.)
<<<PAGE 179>>>
1201     call troot(bfp,ccurve,xi,xf,xbfp,rstatus)
1202     if(rstatus.eq.'no root')then
1203     vbfp=0.
1204     else
1205     thetafp=bfp(xbfp)
1206     ttime=(thetafp-theta0)/crate
1207     vbfp=1.-exp(-thetafp**power(1)*ttime**power(2))
1208     end if
1209c if no interection between fp and curve,
1210     if(xfp.eq.0.)then
1211     va=1.-vx
1212     vf=vbfp
1213     vb=vx-vbfp
1214     go to 100
1215     end if
1216c if no intersection between bfp and curve,(should also no intection
1217c between fp and curve)
1218     if(xbfp.eq.0.)then
1219     va=1.-vx
1220     vb=vx
1221     go to 100
1222     end if
1223c if both has intersection ,
1224     if(xfp.gt.0.and.xbfp.gt.0.)then
1225     va=1.-vx
1226     vf=vfp
1227     vp=vbfp-vfp
1228     vb=vx-vbfp
1229     go to 100
1230     end if
1231     end if
1232c*****************************************************
1233c Martensite area checking
1234c*****************************************************
1235     if(bm(x).gt.theta.and.a00(x).lt.theta)then
1236     area='m area'
1237c finding interection between curve and fp
1238     xi=log(0.7)
1239     xf=log(2000.)
1240     call troot(fp,ccurve,xi,xf,xfp,rstatus)
1241     if(rstatus.eq.'no root')then
1242     vfp=0.
1243     else
1244     thetafp=fp(xfp)
1245     ttime=(thetafp-theta0)/crate
1246     vfp=1.-exp(-thetafp**power(1)*ttime**power(2))
1247     end if
1248c finding interection between curve and bfp
1249     xi=log(0.23)
1250     xf=log(6.)
<<<PAGE 180>>>
1251     call troot(bfp,ccurve,xi,xf,xbfp,rstatus)
1252     if(rstatus.eq.'no root')then
1253     vbfp=0.
1254     else
1255     thetafp=bfp(xbfp)
1256     ttime=(thetafp-theta0)/crate
1257     vbfp=1.-exp(-thetafp**power(1)*ttime**power(2))
1258     end if
1259c finding intersection between curve and bm
1260     xi=log(0.1)
1261     xf=log(1.7)
1262     call troot(bm,ccurve,xi,xf,xbm,rstatus)
1263c vbm must have root
1264     thetafp=bm(xbm)
1265     ttime=(thetafp-theta0)/crate
1266     vbm=1.-exp(-thetafp**power(1)*ttime**power(2))
1267c if no intersection between fp and curve
1268     if(xfp.eq.0.)then
1269     va=1.-vx
1270     vf=vbfp
1271     vb=vbm-vbfp
1272     vm=vx-vbm
1273     go to 100
1274     end if
1275c if no intersection between bfp and curve,(should also no intection
1276c between fp and curve)
1277     if(xbfp.eq.0.)then
1278     va=1.-vx
1279     vb=vbm
1280     vm=vx-vbm
1281     go to 100
1282     end if
1283c if both has intersection ,
1284     if(xfp.gt.0.and.xbfp.gt.0.)then
1285     va=1.-vx
1286     vf=vfp
1287     vp=vbfp-vfp
1288     vb=vbm-vbfp
1289     vm=vx-vbm
1290     go to 100
1291     end if
1292     end if
1293c*****************************************************
1294c After transformation area checking
1295c*****************************************************
1296c in 6 area, remain the same
1297     if(a00(x).gt.theta)then
1298     area='no a area'
1299c check if has fp root
1300     xi=log(0.7)
<<<PAGE 181>>>
1301     xf=log(2000.)
1302     call troot(fp,ccurve,xi,xf,xfp,rstatus)
1303c if no root then is on the left side 1 and 2 intersections
1304     if(rstatus.eq.'no root')then
1305c check if on the 2 intersection area
1306                         xi=log(0.23)
1307                         xf=log(6.)
1308                         call troot(bfp,ccurve,xi,xf,xbfp,rstatus)
1309c if no root on bfp then only in 1 section area
1310                     if(rstatus.eq.'no root')then
1311                         xi=log(0.1)
1312                         xf=log(1.7)
1313                         call troot(bm,ccurve,xi,xf,xbm,rstatus)
1314                         thetafp=bm(xbm)
1315                         ttime=(thetafp-theta0)/crate
1316                         vbm=1.-exp(-thetafp**power(1)*ttime**power(2))
1317                         va=0.
1318         vf=0.
1319                         vp=0.
1320                         vb=vbm
1321                         vm=1.-vbm
1322                         go to 100
1323         else
1324c if has root on bfp then on 2 section
1325c finding value for bfp
1326                         thetafp=bfp(xbfp)
1327                         ttime=(thetafp-theta0)/crate
1328                         vbfp=1.-exp(-thetafp**power(1)*ttime**power(2))
1329c finding value for bm
1330                         xi=log(0.1)
1331                         xf=log(1.7)
1332                         call troot(bm,ccurve,xi,xf,xbm,rstatus)
1333                         thetafp=bm(xbm)
1334                         ttime=(thetafp-theta0)/crate
1335                         vbm=1.-exp(-thetafp**power(1)*ttime**power(2))
1336                         vf=vbfp
1337                         vb=vbm-vbfp
1338                         vm=1.-vbm
1339         go to 100
1340       end if
1341c *****************************************************
1342c if fp has root
1343c *****************************************************
1344     else
1345c check if bfp has root
1346         xi=log(0.23)
1347         xf=log(6.)
1348         call troot(bfp,ccurve,xi,xf,xbfp,rstatus)
1349c if bfp has no root then on the right side of 1 section
1350                     if(rstatus.eq.'no root')then
<<<PAGE 182>>>
1351         thetafp=fp(xfp)
1352         ttime=(thetafp-theta0)/crate
1353                         va=0.
1354                         vf=1.-exp(-thetafp**power(1)*ttime**power(2))
1355                         vp=1.-vf
1356                         vb=0.
1357         vm=0.
1358                         go to 100
1359       else
1360c if fp has root check if bm has root
1361                         xi=log(0.1)
1362                         xf=log(1.7)
1363                         call troot(bm,ccurve,xi,xf,xbm,rstatus)
1364c if bm has not root then in the middle of 2 section area
1365                     if(rstatus.eq.'no root')then
1366c finding value of fp
1367                         thetafp=fp(xfp)
1368                         ttime=(thetafp-theta0)/crate
1369                         vfp=1.-exp(-thetafp**power(1)*ttime**power(2))
1370c finding value of bfp
1371                         thetafp=bfp(xbfp)
1372                         ttime=(thetafp-theta0)/crate
1373                         vbfp=1.-exp(-thetafp**power(1)*ttime**power(2))
1374         va=0.
1375                         vf=vfp
1376                         vp=vbfp-vfp
1377                         vb=1.-vbfp
1378         vm=0.
1379                         go to 100
1380       else
1381c if bm has root then in the 3 section area
1382c finding valuve of fp
1383                         thetafp=fp(xfp)
1384                         ttime=(thetafp-theta0)/crate
1385                         vfp=1.-exp(-thetafp**power(1)*ttime**power(2))
1386c finding value of bfp
1387                         thetafp=bfp(xbfp)
1388                         ttime=(thetafp-theta0)/crate
1389                         vbfp=1.-exp(-thetafp**power(1)*ttime**power(2))
1390c finding value of bm
1391                         call troot(bm,ccurve,xi,xf,xbm,rstatus)
1392                         thetafp=bm(xbm)
1393                         ttime=(thetafp-theta0)/crate
1394                         vbm=1.-exp(-thetafp**power(1)*ttime**power(2))
1395                         va=0.
1396                         vf=vfp
1397                         vp=vbfp-vfp
1398                         vb=vbm-vbfp
1399                         vm=1.-vbm
1400                         go to 100
<<<PAGE 183>>>
1401         end if
1402         end if
1403       end if
1404       end if
1405 100  return
1406     end
1407
1408
1409
1410c This program is to generate the CCT diagram on page 107
1411c 2/28/90 by Albert Sheng
1412     subroutine cctcurve
1413     implicit double precision (a-h,o-z)
1414     open(8,file='x')
1415     open(9,file='a100.y')
1416     open(10,file='a90.y')
1417     open(11,file='a50.y')
1418     open(12,file='a10.y')
1419     open(13,file='a00.y')
1420     open(14,file='bm.x')
1421     open(15,file='bm.y')
1422     open(16,file='bfp.x')
1423     open(17,file='bfp.y')
1424     open(18,file='fp.x')
1425     open(19,file='fp.y')
1426
1427     do 10 x=log(0.1),log(2000.),(log(2000.)-log(0.1))/200.
1428c output a100 curve
1429     write(8,*)x
1430     write(9,*)a100(x)
1431     write(10,*)a90(x)
1432     write(11,*)a50(x)
1433     write(12,*)a10(x)
1434     write(13,*)a00(x)
1435c plot bm curve
1436     if(x.le.log(1.7))then
1437     write(14,*)x
1438     write(15,*)bm(x)
1439     end if
1440c plot bfp curve
1441     if(x.ge.log(0.23).and.x.le.log(6.))then
1442     write(16,*)x
1443     write(17,*)bfp(x)
1444     end if
1445c plot fp curve
1446     if(x.ge.log(0.7).and.x.le.log(2000.))then
1447     write(18,*)x
1448     write(19,*)fp(x)
1449     end if
1450 10   continue
<<<PAGE 184>>>
1451     return
1452     end
1453
1454
1455     function xbar(time,theta)
1456c xbar function transfer time domain into log(bardiameter) domain
1457     implicit double precision (a-h,o-z)
1458     data c0,c1,e0,e1,e2/2.20626887318564,1.23812868667821,
1459    .6.88511125225169,9.362976704534345E-003,0.211150819432928/
1460     aa=log(0.1e0)
1461     bb=log(2500.e0)
1462     thetap=(2.*theta-1.1)/0.7
1463     b0=c0+c1*thetap
1464     b1=e0+e1*thetap+e2*(2.*thetap**2-1.)
1465     xbar=0.5*((log(time)-b0)*(bb-aa)/b1+aa+bb)
1466     return
1467     end
1468
1469
1470c a100_x and a100_y 100% austenite
1471c when x=0 austenite >0
1472     function a100(x)
1473     implicit double precision (a-h,o-z)
1474     dimension b(7)
1475     data b/695.765781907970,
1476    .      133.958278976231 ,
1477    .      -77.7480995152071,
1478    .      45.2662046740160,
1479    .      -23.8196967436091,
1480    .      11.9087474261754,
1481    .      -6.44806908880682/
1482     aa=log(0.1)
1483     bb=log(2000.)
1484c change the range from [a,b] to [-1,1]
1485     z=(2.*x-aa-bb)/(bb-aa)
1486     a100=0.
1487     do 30 i=1,7
1488     a100=a100+b(i)*cheb(i-1,z)
1489 30   continue
1490     return
1491     end
1492
1493c a90_x and a90_y 90% austenite
1494c when x=0 austenite >0
1495     function a90(x)
1496     implicit double precision (a-h,o-z)
1497     dimension b(5)
1498     data b/650.683978264756,
1499    .      156.670409819559,
1500    .      -84.6470852735050,
<<<PAGE 185>>>
1501    .      30.3973081512585,
1502    .      4.89810687958947/
1503     aa=log(0.1)
1504     bb=log(2000.)
1505c change the range from [a,b] to [-1,1]
1506     z=(2.*x-aa-bb)/(bb-aa)
1507     a90=0.
1508     do 30 i=1,5
1509     a90=a90+b(i)*cheb(i-1,z)
1510 30   continue
1511     return
1512     end
1513
1514
1515c a50_x and a50_y 50% austenite
1516c when x=0 austenite >0
1517     function a50(x)
1518     implicit double precision (a-h,o-z)
1519     dimension b(5)
1520     data b/606.032115323779,
1521    .      172.777130033864,
1522    .      -91.5632640627293,
1523    .      26.1981949620063,
1524    .      0.948907420028569/
1525     aa=log(0.1)
1526     bb=log(2000.)
1527c change the range from [a,b] to [-1,1]
1528     z=(2.*x-aa-bb)/(bb-aa)
1529     a50=0.
1530     do 30 i=1,5
1531     a50=a50+b(i)*cheb(i-1,z)
1532 30   continue
1533     return
1534     end
1535
1536c a10_x and a10_y 10% austenite
1537c when x=0 austenite >0
1538     function a10(x)
1539     implicit double precision (a-h,o-z)
1540     dimension b(7)
1541     data b/531.156389047532,
1542    .      196.548358737901,
1543    .      -80.6353477280484,
1544    .      2.44779837281945,
1545    .      26.2913413670471,
1546    .      -23.9521856933793,
1547    .      6.71633055313402/
1548     aa=log(0.1)
1549     bb=log(2000.)
1550c change the range from [a,b] to [-1,1]
<<<PAGE 186>>>
1551     z=(2.*x-aa-bb)/(bb-aa)
1552     a10=0.
1553     do 30 i=1,7
1554     a10=a10+b(i)*cheb(i-1,z)
1555 30   continue
1556     return
1557     end
1558
1559
1560c a00_x and a00_y 00% austenite
1561c when x=0 austenite >0
1562     function a00(x)
1563     implicit double precision (a-h,o-z)
1564     dimension b(19)
1565     data b/472.141347250132,243.520380356513,-79.6737084675743,
1566    .-23.2041286035158,44.0300232082725,-11.8753451139910,
1567    .-16.9408757302420,14.9793534946935,-0.169506114918057,
1568    .-9.81216287635566,6.21927132676693,2.91903857473304,
1569    .-5.38626535612094,1.82154078716601,3.66660800892100,
1570    .-2.84846490316363,-0.293821930465738,2.23664261944657,
1571    .-1.32398968433389/
1572     aa=log(0.1)
1573     bb=log(2000.)
1574c change the range from [a,b] to [-1,1]
1575     z=(2.*x-aa-bb)/(bb-aa)
1576     a00=0.
1577     do 30 i=1,19
1578     a00=a00+b(i)*cheb(i-1,z)
1579 30   continue
1580     return
1581     end
1582
1583
1584
1585c mb_x and mb_y martensite and bainite
1586c when x=0 mb >0
1587     function bm(x)
1588     implicit double precision (a-h,o-z)
1589     dimension b(3)
1590     data b/389.395580261642,
1591    .      -15.3883470388454,
1592    .      -4.46104154972445/
1593     aa=log(0.1)
1594     bb=log(1.7)
1595c change the range from [a,b] to [-1,1]
1596     z=(2.*x-aa-bb)/(bb-aa)
1597     bm=0.
1598     do 30 i=1,3
1599     bm=bm+b(i)*cheb(i-1,z)
1600 30   continue
<<<PAGE 187>>>
1601     return
1602     end
1603
1604c bfp_x and bfp_y bainite, pearlite and fearlite
1605c when x=0 bfp >0
1606     function bfp(x)
1607     implicit double precision (a-h,o-z)
1608     dimension b(3)
1609     data b/586.345677043283,
1610    .      -14.4135643311956,
1611    .      -0.442915455170996/
1612     aa=log(0.23)
1613     bb=log(6.)
1614c change the range from [a,b] to [-1,1]
1615     z=(2.*x-aa-bb)/(bb-aa)
1616     bfp=0.
1617     do 30 i=1,3
1618     bfp=bfp+b(i)*cheb(i-1,z)
1619 30   continue
1620     return
1621     end
1622
1623
1624c fp_x and bf_y fearlite and pearlite
1625c when x=0 fp >0
1626     function fp(x)
1627     implicit double precision (a-h,o-z)
1628     dimension b(4)
1629     data b/653.107184719490,
1630    .      42.4351023833193,
1631    .      -12.3380263995331,
1632    .      2.61277979437840/
1633     aa=log(0.7)
1634     bb=log(2000.)
1635c change the range from [a,b] to [-1,1]
1636     z=(2.*x-aa-bb)/(bb-aa)
1637     fp=0.
1638     do 30 i=1,4
1639     fp=fp+b(i)*cheb(i-1,z)
1640 30   continue
1641     return
1642     end
1643
1644
1645
1646
1647c c chebychev polynomial
1648     function cheb(n,x)
1649     implicit double precision (a-h,o-z)
1650     cheb0=1.
<<<PAGE 188>>>
1651     cheb1=x
1652     if(n.eq.0)cheb=cheb0
1653     if(n.eq.1)cheb=cheb1
1654     if(n.ge.2)then
1655     nterm=1
1656 10   nterm=nterm+1
1657     cheb=2.*x*cheb1-cheb0
1658     cheb0=cheb1
1659     cheb1=cheb
1660     if(nterm.lt.n)go to 10
1661     end if
1662     return
1663     end
1664
1665
1666     subroutine troot(f1,f2,xi,xfi,rootx,rstatus)
1667     implicit double precision (a-h,o-z)
1668     dimension xroot(5)
1669     character*20 rstatus
1670     data eps/1.e-4/
1671     f(x)=f1(x)-f2(x)
1672     iroot=0
1673     xf=xi+0.1
1674     a=f(xi)
1675 93  b=f(xf)
1676     k=0
1677     s=xf
1678     t=b
1679     if(a*b)2,2,4
1680 2   u=xf-b*(xf-xi)/(b-a)
1681     k=k+1
1682     if(abs(u-xf)-eps)5,5,6
1683 6   xi=xf
1684     a=b
1685     xf=u
1686     b=f(u)
1687     if(k-200)2,2,4
1688 5   xroot(iroot+1)=u
1689     iroot=iroot+1
1690 4   a=t
1691     xi=s
1692     xf=s+0.1
1693     if(xf-xfi)93,30,30
1694 30  if(iroot.ge.1)then
1695     rootx=xroot(1)
1696     rstatus='has root'
1697     end if
1698     if(iroot.eq.0)then
1699     rootx=0.
1700     rstatus='no root'
<<<PAGE 189>>>
1701     end if
1702     return
1703     end
1704c cooling curve for current position
1705c this x represents logx=x' already
1706c xbar function transfer time domain into log(bardiameter) domai\n
1707     function ccurve(x)
1708     implicit double precision (a-h,o-z)
1709     common/cool/crate,theta0,thetaf,timef
1710     data c0,c1,e0,e1,e2/2.20626887318564,1.23812868667821,
1711    .6.88511125225169,9.362976704534345E-003,0.211150819432928/
1712c normalize the theta
1713     thetan=thetaf/theta0
1714     aa=log(0.1e0)
1715     bb=log(2500.e0)
1716     thetap=(2.*thetan-1.1)/0.7
1717     b0=c0+c1*thetap
1718     b1=e0+e1*thetap+e2*(2.*thetap**2-1.)
1719     ccurve=crate*exp(b0+b1*(2.*x-aa-bb)/(bb-aa))+theta0
1720     return
1721     end
1722
1723
1724c finding the volume fraction vx, vx represents the amout of
1725c austensite beeing transform
1726c x1,x2,x3,x4,x5 are xbar
1727c y1,y2,y3,y4,y4 are theta
1728     subroutine findvx(x1,x2,x3,x4,x5,
1729    .             y1,y2,y3,y4,y5,x0,vx,theta)
1730     implicit double precision (a-h,o-z)
1731     dimension a(2,2),f(2),x(5),y(5),c(5)
1732     common/cool/crate,theta0,thetaf,timef
1733     common/vcoef/power(2)
1734     data c0,c1,e0,e1,e2/2.20626887318564,1.23812868667821,
1735    .6.88511125225169,9.362976704534345E-003,0.211150819432928/
1736c min at beginning vx=0.01 log(-log(1-vx)) vx=0.01--->0.99
1737     data c/-4.6,-2.25,-0.36651,0.834,1.527/
1738c 10e-5
1739c     data a,b,c/-11.5,-0.3665,2.4434/
1740c normalize the theta
1741     thetan=thetaf/theta0
1742     vx=0.
1743     aa=log(0.1)
1744     bb=log(2500.)
1745     thetap=(2.*thetan-1.1)/0.7
1746     b0=c0+c1*thetap
1747     b1=e0+e1*thetap+e2*(2.*thetap**2-1.)
1748     x(1)=x1
1749     x(2)=x2
1750     x(3)=x3
<<<PAGE 190>>>
1751     x(4)=x4
1752     x(5)=x5
1753     y(1)=y1
1754     y(2)=y2
1755     y(3)=y3
1756     y(4)=y4
1757     y(5)=y5
1758     a(1,1)=0.
1759     a(1,2)=0.
1760     a(2,1)=0.
1761     a(2,2)=0.
1762     f(1)=0.
1763     f(2)=0.
1764     power(1)=0.
1765     power(2)=0.
1766c change the domain from xbar to log(cooling time)
1767     do 10 i=1,5
1768     clog=(b0+b1*(2.*x(i)-aa-bb)/(bb-aa))
1769     a(1,1)=a(1,1)+log(y(i))*log(y(i))
1770     a(1,2)=a(1,2)+log(y(i))*clog
1771     a(2,2)=a(2,2)+clog*clog
1772     f(1)=f(1)+log(y(i))*c(i)
1773     f(2)=f(2)+clog*c(i)
1774 10   continue
1775     a(2,1)=a(1,2)
1776     call dlslsf(2,a,2,f,power)
1777c     print*,'power=',power(1),power(2)
1778c if thetaf is outside the area no transformation occurs
1779     if(a00(x0).gt.theta)then
1780     vx=1.
1781     go to 20
1782     end if
1783c using the Avrami equation
1784     ttime=(theta-theta0)/crate
1785     if(abs(thetaf**power(1)*ttime**power(2)).gt.1.e05)then
1786     vx=1.
1787     else
1788     vx=1.-exp(-theta**power(1)*ttime**power(2))
1789     end if
1790 20   return
1791     end
1792
1793
1794
1795     subroutine treform
1796     implicit double precision (a-h,o-z)
1797     parameter(nmax=225,nemax=196,nbmax=60)
1798     common/geometry/nnode,nelem,time,dtime,beta,nbc,nbcq,nbct,ierr
1799     common/temperature/theta(nmax),gtheta(nmax),ptheta(nmax),
1800    .             dtheta(nmax),ptk3(nmax),tk3(nmax)
<<<PAGE 191>>>
1801     common/shape/xcod(nmax),ycod(nmax),iel(nemax,4)
1802     common/phase/strnph(nmax),pstrnph(nmax),dstrnph(nmax),dvf(nmax),
1803    .         va(nmax),vb(nmax),vf(nmax),vp(nmax),vm(nmax),tmax(nmax)
1804     theta0=870.
1805     do 10 i=1,nnode
1806c determine the current total phase strain
1807     strnph(i)=(vb(i)*0.033+vm(i)*0.044)/3.
1808c     strnph(i)=vm(i)*0.044/3.
1809c   delterme the increment phase strain
1810     dstrnph(i)=strnph(i)-pstrnph(i)
1811c replace the previous phase strain for the next time increment
1812     pstrnph(i)=strnph(i)
1813c calculating the temperature increment
1814     dtheta(i)=theta(i)-ptheta(i)
1815c restore the previous value
1816     ptheta(i)=theta(i)
1817     ptk3(i)=tk3(i)
1818 10   continue
1819     return
1820     end
1821
1822
1823
1824     subroutine toutput
1825     implicit double precision (a-h,o-z)
1826     parameter(nmax=225,nemax=196,nbmax=60)
1827     character*50 id,tpath,eppath,cctpath,coupath,pcase,matpath,nrun,
1828    .         nvid,pnvid,cname,epcase
1829     common/path/id,tpath,eppath,cctpath,coupath,pcase,matpath,nrun,
1830    .         nvid,pnvid,cname,epcase
1831     common/geometry/nnode,nelem,time,dtime,beta,nbc,nbcq,nbct,ierr
1832     common/shape/xcod(nmax),ycod(nmax),iel(nemax,4)
1833     common/volume/sfrac(nmax),ffrac(nmax),sdensity(nmax),fdensity(nmax)
1834     common/growth/psfrac(nmax),growth(nemax,2)
1835     common/temperature/theta(nmax),gtheta(nmax),ptheta(nmax),
1836    .             dtheta(nmax),ptk3(nmax),tk3(nmax)
1837     common/phase/strnph(nmax),pstrnph(nmax),dstrnph(nmax),dvf(nmax),
1838    .         va(nmax),vb(nmax),vf(nmax),vp(nmax),vm(nmax),tmax(nmax)
1839     write(8,*)'the current time is ',time
1840     if(id.eq.'mixed'.or.cctpath.eq.'phase')
1841    .   write(9,*)'the current time is ',time
1842c    write(8,*)'node  temperature (K)   d temperature (K)'
1843     if(id.eq.'mixed'.and.cctpath.eq.'no phase')
1844    .   write(9,*)'node    volume fracion of solid'
1845     if(cctpath.eq.'phase')
1846    .   write(9,*)'
1847    .node, fraction, austensite, pearlite, ferrite,bainite, martensite, phase strain'
1848     do 10 i=1,nnode
1849     if(tpath.ne.'no theta')write(8,101)i,theta(i)
1850c    if(tpath.ne.'no theta')write(8,*)theta(i)
<<<PAGE 192>>>
1851     if(id.eq.'mixed'.and.cctpath.eq.'no phase')write(9,101)i,sfrac(i)
1852     if(cctpath.eq.'phase')
1853    . write(9,707)i,sfrac(i),va(i),vp(i),vf(i),vb(i),vm(i),dstrnph(i)
1854 10   continue
1855c determine the crystal growth
1856     if(nvid.eq.'mixed'.and.pnvid.eq.'mixed')then
1857     write(14,*)'the current time is ',time
1858     write(14,*)'node  x growth direction      y growth direction'
1859     do 20 ne=1,nelem
1860     ip1=iel(ne,1)
1861     ip2=iel(ne,2)
1862     ip3=iel(ne,3)
1863     ip4=iel(ne,4)
1864     cvolume=( sfrac(ip1)+ sfrac(ip2)+ sfrac(ip3)+ sfrac(ip4))*0.25
1865     pvolume=(psfrac(ip1)+psfrac(ip2)+psfrac(ip3)+psfrac(ip4))*0.25
1866c only when if solidified,
1867     if(cvolume.gt.pvolume)then
1868     call grow(xcod(ip1),ycod(ip1),xcod(ip2),ycod(ip2),
1869    .         xcod(ip3),ycod(ip3),xcod(ip4),ycod(ip4),
1870    .         theta(ip1),theta(ip2),theta(ip3),theta(ip4),
1871    .         growth(ne,1),growth(ne,2))
1872     end if
1873     write(14,202)ne,growth(ne,1),growth(ne,2)
1874 20   continue
1875     end if
1876 101  format(i3,1(',',e10.4))
1877c 101  format(i3,2(',',e10.4))
1878 707  format(i3,7(',',e10.4))
1879 202  format(i3,2(',',e10.4))
1880     return
1881     end
1882
1883
1884     subroutine grow(x1,y1,x2,y2,x3,y3,x4,y4,th1,th2,th3,th4,
1885    .             growthx,growthy)
1886     implicit double precision (a-h,o-z)
1887     dimension x(4),y(4),xi(0:2),eta(0:2),shapn(4),vjn(2,2),derin(2,4)
1888     data xi   / 0.,-0.57735026,0.57735026/
1889     data eta  / 0.,-0.57735026,0.57735026/
1890c store the coordinate in the local array
1891     x(1)=x1
1892     y(1)=y1
1893     x(2)=x2
1894     y(2)=y2
1895     x(3)=x3
1896     y(3)=y3
1897     x(4)=x4
1898     y(4)=y4
1899     growthx=0.
1900     growthy=0.
<<<PAGE 193>>>
1901     dvolume=0.
1902     do 30 ixi=1,2
1903     do 40 ieta=1,2
1904c define the shape function in an usual way
1905     shapn(1)=(1.-xi(ixi))*(1.-eta(ieta))/4.
1906     shapn(2)=(1.+xi(ixi))*(1.-eta(ieta))/4.
1907     shapn(3)=(1.+xi(ixi))*(1.+eta(ieta))/4.
1908     shapn(4)=(1.-xi(ixi))*(1.+eta(ieta))/4.
1909c the derivatives using usual shape functions
1910     derin(1,1)=-(1.-eta(ieta))/4.
1911     derin(1,2)= (1.-eta(ieta))/4.
1912     derin(1,3)= (1.+eta(ieta))/4.
1913     derin(1,4)=-(1.+eta(ieta))/4.
1914
1915     derin(2,1)=-(1.-xi(ixi))/4.
1916     derin(2,2)=-(1.+xi(ixi))/4.
1917     derin(2,3)= (1.+xi(ixi))/4.
1918     derin(2,4)= (1.-xi(ixi))/4.
1919c initilize the jacobian matrix
1920     do 50 i=1,2
1921     do 60 j=1,2
1922     vjn(i,j)=0.
1923 60   continue
1924 50   continue
1925c define jacobian components
1926     do 100 nn=1,4
1927c jacobian of usual shape functions
1928     vjn(1,1)=vjn(1,1)+derin(1,nn)*x(nn)
1929     vjn(1,2)=vjn(1,2)+derin(1,nn)*y(nn)
1930     vjn(2,1)=vjn(2,1)+derin(2,nn)*x(nn)
1931     vjn(2,2)=vjn(2,2)+derin(2,nn)*y(nn)
1932 100  continue
1933c calculate the jacobian
1934     vjacon=vjn(1,1)*vjn(2,2)-vjn(1,2)*vjn(2,1)
1935     dn1x= (derin(1,1)*vjn(2,2)-derin(2,1)*vjn(1,2))/vjacon
1936     dn2x= (derin(1,2)*vjn(2,2)-derin(2,2)*vjn(1,2))/vjacon
1937     dn3x= (derin(1,3)*vjn(2,2)-derin(2,3)*vjn(1,2))/vjacon
1938     dn4x= (derin(1,4)*vjn(2,2)-derin(2,4)*vjn(1,2))/vjacon
1939     dn1y=(-derin(1,1)*vjn(2,1)+derin(2,1)*vjn(1,1))/vjacon
1940     dn2y=(-derin(1,2)*vjn(2,1)+derin(2,2)*vjn(1,1))/vjacon
1941     dn3y=(-derin(1,3)*vjn(2,1)+derin(2,3)*vjn(1,1))/vjacon
1942     dn4y=(-derin(1,4)*vjn(2,1)+derin(2,4)*vjn(1,1))/vjacon
1943c determine the normal unit vector of temperature
1944     growthx=growthx+(dn1x*th1+dn2x*th2+dn3x*th3+dn4x*th4)
1945     growthy=growthy+(dn1y*th1+dn2y*th2+dn3y*th3+dn4y*th4)
1946c volume
1947     dvolume=dvolume+vjacon
1948 40   continue
1949 30   continue
1950     rr=sqrt(growthx*growthx+growthy*growthy)
<<<PAGE 194>>>
1951     growthx=growthx/rr
1952     growthy=growthy/rr
1953     return
1954     end
1955
1956
1957
1958     subroutine forms
1959     implicit double precision (a-h,o-z)
1960     parameter(nmax=225,nemax=196,nbmax=60)
1961     character*40 sbc(2*nmax)
1962     common/matrix/sf1(2*nmax,2*nmax),sf3(2*nmax)
1963     common/geometry/nnode,nelem,time,dtime,beta,nbc,nbcq,nbct,ierr
1964     common/shape/xcod(nmax),ycod(nmax),iel(nemax,4)
1965     common/temperature/theta(nmax),gtheta(nmax),ptheta(nmax),
1966    .             dtheta(nmax),ptk3(nmax),tk3(nmax)
1967     common/solid/su(2*nmax),du(2*nmax),psu(2*nmax)
1968     common/phase/strnph(nmax),pstrnph(nmax),dstrnph(nmax),dvf(nmax),
1969    .         va(nmax),vb(nmax),vf(nmax),vp(nmax),vm(nmax),tmax(nmax)
1970     common/s_boundary/sbc,svalue(2*nmax)
1971     common/s_strain/dstrnxx(nemax,4),dstrnyy(nemax,4),
1972    .           dstrnxy(nemax,4),dstrnzz(nemax,4),
1973    .           dstrnexx(nemax,4),dstrneyy(nemax,4),
1974    .           dstrnexy(nemax,4),dstrnezz(nemax,4),
1975    .           dstrnpxx(nemax,4),dstrnpyy(nemax,4),
1976    .           dstrnpxy(nemax,4),dstrnpzz(nemax,4),pwork(nemax,4)
1977     common/tstrain/tstrnexx(nemax,4),tstrneyy(nemax,4),
1978    .           tstrnexy(nemax,4),tstrnezz(nemax,4),
1979    .           tstrnpxx(nemax,4),tstrnpyy(nemax,4),
1980    .           tstrnpxy(nemax,4),tstrnpzz(nemax,4),
1981    .           tstrnxx(nemax,4),tstrnyy(nemax,4),
1982    .           tstrnxy(nemax,4),
1983    .           p_zone(nemax,4)
1984     common/volume/sfrac(nmax),ffrac(nmax),sdensity(nmax),fdensity(nmax)
1985     common/s_link/sk(8,8),skvp(8),skdi(8)
1986c initialize the matrix
1987     do 10 j=1,2*nnode
1988     do 20 i=1,2*nnode
1989     sf1(i,j)=0.
1990 20   continue
1991     sf3(j)=0.
1992 10   continue
1993c calculating the matrics components
1994     do 50 ne=1,nelem
1995     ip1=iel(ne,1)
1996     ip2=iel(ne,2)
1997     ip3=iel(ne,3)
1998     ip4=iel(ne,4)
1999c calculating the submatrics
2000c if the element is totally fluid, then only leave diagonal term be 1
<<<PAGE 195>>>
2001     call sshape(xcod(ip1),ycod(ip1),xcod(ip2),ycod(ip2),
2002    .         xcod(ip3),ycod(ip3),xcod(ip4),ycod(ip4),
2003    .       theta(ip1),theta(ip2),theta(ip3),theta(ip4),
2004    .      dtheta(ip1),dtheta(ip2),dtheta(ip3),dtheta(ip4),
2005    .     pstrnph(ip1),pstrnph(ip2),pstrnph(ip3),pstrnph(ip4),
2006    .     tstrnpxx(ne,1),tstrnpyy(ne,1),tstrnpxy(ne,1),tstrnpzz(ne,1),
2007    .     tstrnpxx(ne,2),tstrnpyy(ne,2),tstrnpxy(ne,2),tstrnpzz(ne,2),
2008    .     tstrnpxx(ne,3),tstrnpyy(ne,3),tstrnpxy(ne,3),tstrnpzz(ne,3),
2009    .     tstrnpxx(ne,4),tstrnpyy(ne,4),tstrnpxy(ne,4),tstrnpzz(ne,4))
2010c accumulate the submatrics
2011     do 60 i=1,4
2012     ip=iel(ne,i)
2013     do 70 j=1,4
2014     jp=iel(ne,j)
2015     sf1(2*ip-1,2*jp-1)=sf1(2*ip-1,2*jp-1)+sk(2*i-1,2*j-1)
2016     sf1(2*ip-1,2*jp  )=sf1(2*ip-1,2*jp  )+sk(2*i-1,2*j  )
2017     sf1(2*ip  ,2*jp-1)=sf1(2*ip  ,2*jp-1)+sk(2*i  ,2*j-1)
2018     sf1(2*ip  ,2*jp  )=sf1(2*ip  ,2*jp  )+sk(2*i  ,2*j  )
2019 70   continue
2020c accumulate the inelastic term
2021     sf3(2*ip-1)=sf3(2*ip-1)+skvp(2*i-1)+skdi(2*i-1)
2022     sf3(2*ip  )=sf3(2*ip  )+skvp(2*i  )+skdi(2*i  )
2023 60   continue
2024 50   continue
2025c add boundary condition and arrange the system equation
2026     do 100 i=1,nnode
2027c x displacement prescribed
2028     if(sbc(2*i-1).eq.'x solid displ prescribed')then
2029     do 120 j=1,2*nnode
2030     sf3(j)=sf3(j)-sf1(j,2*i-1)*svalue(2*i-1)
2031     sf1(2*i-1,j)=0.
2032     sf1(j,2*i-1)=0.
2033 120  continue
2034     sf1(2*i-1,2*i-1)=1.
2035     sf3(2*i-1)=svalue(2*i-1)
2036     end if
2037c y displacement prescribed
2038     if(sbc(2*i).eq.'y solid displ prescribed')then
2039     do 130 j=1,2*nnode
2040     sf3(j)=sf3(j)-sf1(j,2*i  )*svalue(2*i  )
2041     sf1(2*i  ,j)=0.
2042     sf1(j,2*i  )=0.
2043 130  continue
2044     sf1(2*i  ,2*i  )=1.
2045     sf3(2*i  )=svalue(2*i  )
2046     end if
2047c x force prescribed
2048     if(sbc(2*i-1).eq.'x solid force prescribed')
2049    .sf3(2*i-1)=sf3(2*i-1)+svalue(2*i-1)
2050c y force prescribed
<<<PAGE 196>>>
2051     if(sbc(2*i  ).eq.'y solid force prescribed')
2052    .sf3(2*i  )=sf3(2*i  )+svalue(2*i  )
2053 100  continue
2054     return
2055     end
2056
2057
2058     subroutine sshape(x1,y1,x2,y2,x3,y3,x4,y4,th1,th2,th3,th4,
2059    .           dtheta1,dtheta2,dtheta3,dtheta4,
2060    .           depsph1,depsph2,depsph3,depsph4,
2061    .     spxx1,spyy1,spxy1,spzz1,spxx2,spyy2,spxy2,spzz2,
2062    .     spxx3,spyy3,spxy3,spzz3,spxx4,spyy4,spxy4,spzz4)
2063     implicit double precision (a-h,o-z)
2064     dimension x(4),y(4),xi(0:2),eta(0:2),shapn(4),vjn(2,2),b(3,8),
2065    .         derin(2,4),dstrnp(3,4),pemode(3,3)
2066     character*50 id,tpath,eppath,cctpath,coupath,pcase,matpath,nrun,
2067    .         nvid,pnvid,cname,epcase
2068     common/path/id,tpath,eppath,cctpath,coupath,pcase,matpath,nrun,
2069    .         nvid,pnvid,cname,epcase
2070     common/sconst/emode(3,3),rmu,rlambda,e,poisson,bulk,expcof
2071     common/s_link/sk(8,8),skvp(8),skdi(8)
2072     data xi   / 0.,-0.57735026,0.57735026/
2073     data eta  / 0.,-0.57735026,0.57735026/
2074     expcof=1.17e-05
2075     do 10 j=1,8
2076     skvp(j)=0.
2077     skdi(j)=0.
2078     do 20 i=1,8
2079     sk(i,j)=0.
2080 20   continue
2081     do 30 k=1,3
2082     b(k,j)=0.
2083 30   continue
2084 10   continue
2085c store the coordinate in the local array
2086     x(1)=x1
2087     y(1)=y1
2088     x(2)=x2
2089     y(2)=y2
2090     x(3)=x3
2091     y(3)=y3
2092     x(4)=x4
2093     y(4)=y4
2094c plane strain relation
2095     if(pcase.eq.'plane strain')then
2096c xx component
2097     dstrnp(1,1)=(spxx1+poisson*spzz1)
2098     dstrnp(1,2)=(spxx2+poisson*spzz2)
2099     dstrnp(1,3)=(spxx3+poisson*spzz3)
2100     dstrnp(1,4)=(spxx4+poisson*spzz4)
<<<PAGE 197>>>
2101c yy component
2102     dstrnp(2,1)=(spyy1+poisson*spzz1)
2103     dstrnp(2,2)=(spyy2+poisson*spzz2)
2104     dstrnp(2,3)=(spyy3+poisson*spzz3)
2105     dstrnp(2,4)=(spyy4+poisson*spzz4)
2106c xy component
2107     dstrnp(3,1)=2.*spxy1
2108     dstrnp(3,2)=2.*spxy2
2109     dstrnp(3,3)=2.*spxy3
2110     dstrnp(3,4)=2.*spxy4
2111     end if
2112c plane stress relation
2113     if(pcase.eq.'plane stress')then
2114c xx component
2115     dstrnp(1,1)=spxx1
2116     dstrnp(1,2)=spxx2
2117     dstrnp(1,3)=spxx3
2118     dstrnp(1,4)=spxx4
2119c yy component
2120     dstrnp(2,1)=spyy1
2121     dstrnp(2,2)=spyy2
2122     dstrnp(2,3)=spyy3
2123     dstrnp(2,4)=spyy4
2124c xy component
2125     dstrnp(3,1)=2.*spxy1
2126     dstrnp(3,2)=2.*spxy2
2127     dstrnp(3,3)=2.*spxy3
2128     dstrnp(3,4)=2.*spxy4
2129     end if
2130c summing up gaussian integratin points
2131     do 60 ixi=1,2
2132     do 70 ieta=1,2
2133c define the order of the internal point
2134     if(ixi.eq.1.and.ieta.eq.1)kk=1
2135     if(ixi.eq.2.and.ieta.eq.1)kk=2
2136     if(ixi.eq.2.and.ieta.eq.2)kk=3
2137     if(ixi.eq.1.and.ieta.eq.2)kk=4
2138c define the shape function in an usual way
2139     shapn(1)=(1.-xi(ixi))*(1.-eta(ieta))/4.
2140     shapn(2)=(1.+xi(ixi))*(1.-eta(ieta))/4.
2141     shapn(3)=(1.+xi(ixi))*(1.+eta(ieta))/4.
2142     shapn(4)=(1.-xi(ixi))*(1.+eta(ieta))/4.
2143c interpolating the temperature according to the nodal temperature
2144     thetaint=th1*shapn(1)+th2*shapn(2)+
2145    .         th3*shapn(3)+th4*shapn(4)
2146c determine the dialational strain increment
2147     dtheta=(dtheta1*shapn(1)+dtheta2*shapn(2)+
2148    .         dtheta3*shapn(3)+dtheta4*shapn(4))
2149     dthstn=(thetaint-300.)*expcof
2150     depsph=depsph1*shapn(1)+depsph2*shapn(2)+
<<<PAGE 198>>>
2151    .       depsph3*shapn(3)+depsph4*shapn(4)
2152c interpolating x and y
2153     xx=x(1)*shapn(1)+x(2)*shapn(2)+x(3)*shapn(3)+x(4)*shapn(4)
2154     yy=y(1)*shapn(1)+y(2)*shapn(2)+y(3)*shapn(3)+y(4)*shapn(4)
2155c modulus for solid
2156     call smodulus(thetaint-dtheta,xx,yy)
2157c replace the previous elastic constant
2158     pemode(1,1)=emode(1,1)
2159     pemode(1,2)=emode(1,2)
2160     pemode(1,3)=emode(1,3)
2161     pemode(2,1)=emode(2,1)
2162     pemode(2,2)=emode(2,2)
2163     pemode(2,3)=emode(2,3)
2164     pemode(3,1)=emode(3,1)
2165     pemode(3,2)=emode(3,2)
2166     pemode(3,3)=emode(3,3)
2167     call smodulus(thetaint,xx,yy)
2168     if(pcase.eq.'plane strain')then
2169c#####
2170     dthstn=dthstn*(1.+poisson)
2171c    dthstn=0.
2172
2173     depsph=depsph*(1.+poisson)
2174c check for inhomogeneous problem
2175c    r=sqrt(xx*xx+yy*yy)
2176c    if(r.le.1.e-02)depsph=6.6e-03*(1.+poisson)
2177     end if
2178c the derivatives using usual shape functions  n
2179     derin(1,1)=-(1.-eta(ieta))/4.
2180     derin(1,2)= (1.-eta(ieta))/4.
2181     derin(1,3)= (1.+eta(ieta))/4.
2182     derin(1,4)=-(1.+eta(ieta))/4.
2183
2184     derin(2,1)=-(1.-xi(ixi))/4.
2185     derin(2,2)=-(1.+xi(ixi))/4.
2186     derin(2,3)= (1.+xi(ixi))/4.
2187     derin(2,4)= (1.-xi(ixi))/4.
2188c initilize the jacobian matrix
2189     do 80 i=1,2
2190     do 90 j=1,2
2191     vjn(i,j)=0.
2192 90   continue
2193 80   continue
2194c define jacobian components
2195     do 100 nn=1,4
2196c jacobian of usual shape functions
2197     vjn(1,1)=vjn(1,1)+derin(1,nn)*x(nn)
2198     vjn(1,2)=vjn(1,2)+derin(1,nn)*y(nn)
2199     vjn(2,1)=vjn(2,1)+derin(2,nn)*x(nn)
2200     vjn(2,2)=vjn(2,2)+derin(2,nn)*y(nn)
