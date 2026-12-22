import pandas as pd,sys,glob,os
src='raw/'
def f(end): return glob.glob(src+'*'+end)[0]
days=[];stops=[]
for per,a,b in [('Before','OEEdataset.csv','DowntimeDataset.csv'),('After','OEEdataset_afterLSS.csv','DowntimeDataset_afterLSS.csv')]:
    d=pd.read_csv(f(a)).dropna(subset=['shiftDate'])
    d.columns=['Date','OEE_raw','A_raw','P','Q','good_s','slow_s','planned_rec_s','ideal','planned_stop_s','unplanned_s','GoodQty','TotalQty']
    run=d.good_s+d.slow_s; pl=run+d.unplanned_s+d.planned_stop_s
    st=pd.read_csv(f(b),encoding='utf-8-sig',low_memory=False).iloc[:,:10].dropna(how='all')
    nm=st[st.iloc[:,4]=='Planned - Not included in OEE']
    nio=nm.iloc[:,9].groupby(nm.iloc[:,0]).sum()*60
    pl=pl-d.Date.map(nio).fillna(0)
    days.append(pd.DataFrame({'Date':pd.to_datetime(d.Date,format='%m/%d/%y').dt.date,'Period':per,'OEE':(run/pl*d.P*d.Q).round(6),'OEE_Recorded':d.OEE_raw.round(6),
      'Availability':(run/pl).round(6),'Performance':d.P,'Quality':d.Q,'GoodQty':d.GoodQty.astype(int),'TotalQty':d.TotalQty.astype(int),'UnplannedMin':(d.unplanned_s/60).round(2)}))
    s=pd.read_csv(f(b),encoding='utf-8-sig',low_memory=False).iloc[:,:10].dropna(how='all')
    s.columns=['Date','Product','StopGroup','Stop','StopType','Location','Comment','Start','End','Minutes']
    s['Date']=pd.to_datetime(s.Date,format='%m/%d/%y').dt.date; s['Period']=per
    s['Location']=s.Location.replace({'-':'Not recorded','ΜΕΤΑΦΟΡΕΑΣ ΑΔΕΙΩΝ ΤΕΛΑΡΩΝ':'EMPTY FRAME CONVEYOR'}).fillna('Not recorded')
    stops.append(s[['Date','Period','Product','StopGroup','Stop','StopType','Location','Minutes']])
D=pd.concat(days);S=pd.concat(stops)
S['Product']=S['Product'].str.replace('Κ','K').str.replace('Η','H')
D.to_csv('data/days.csv',index=False);S.to_csv('data/stops.csv',index=False)
