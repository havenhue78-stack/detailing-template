/* Estonian public holidays: never offered in the booking calendar */
function holiday(d){
  const y=d.getFullYear(),k=(d.getMonth()+1)*100+d.getDate();
  if([101,224,501,623,624,820,1224,1225,1226].includes(k))return true;
  const a=y%19,b=y/100|0,c=y%100,h=(19*a+b-(b/4|0)-((b-((b+8)/25|0)+1)/3|0)+15)%30,l=(32+2*(b%4)+2*(c/4|0)-h-c%4)%7,m=(a+11*h+22*l)/451|0,n=h+l-7*m+114,E=new Date(y,(n/31|0)-1,n%31+1);
  return [-2,0,49].includes(Math.round((new Date(y,d.getMonth(),d.getDate())-E)/864e5));
}
