import pandas as pd, numpy as np
RAW='/mnt/user-data/uploads/ecommerce_business_analysis_dataset.csv'
CITY_STATE={'Ahmedabad':'Gujarat','Bengaluru':'Karnataka','Bhubaneswar':'Odisha','Chennai':'Tamil Nadu','Coimbatore':'Tamil Nadu','Delhi':'Delhi','Guwahati':'Assam','Hyderabad':'Telangana','Jaipur':'Rajasthan','Jalandhar':'Punjab','Kolkata':'West Bengal','Lucknow':'Uttar Pradesh','Ludhiana':'Punjab','Mumbai':'Maharashtra','Noida':'Uttar Pradesh','Patna':'Bihar','Pune':'Maharashtra','Surat':'Gujarat'}
def clean(raw=RAW):
    df=pd.read_csv(raw); log=[]
    n0=len(df)
    d=int(df.duplicated().sum()); df=df.drop_duplicates().reset_index(drop=True)
    log.append(('Exact duplicate rows removed',d,'Dropped repeated rows (same order_id and all fields); first occurrence kept'))
    r=int((df.region!=df.region.str.title()).sum()); df['region']=df.region.str.title()
    log.append(('Region text case fixed (SOUTH/NORTH/WEST)',r,'Converted to Title Case so South/SOUTH are one group'))
    cat_map={'electronics':'Electronics','home & kitchen':'Home & Kitchen','fashion':'Fashion','office supplies':'Office Supplies','sports':'Sports'}
    c=int((df.category!=df.category.str.strip().str.lower().map(cat_map)).sum()); df['category']=df.category.str.strip().str.lower().map(cat_map)
    log.append(('Category spacing/case fixed',c,'Trimmed spaces and standardised names (e.g. " office supplies " -> Office Supplies)'))
    df['data_flag']=''
    def flag(mask,text):
        df.loc[mask,'data_flag']=(df.loc[mask,'data_flag']+text+'; ')
    m=df.discount_pct.isna(); flag(m,'discount missing (set to 0)')
    log.append(('Missing discount_pct filled with 0',int(m.sum()),'ASSUMPTION: blank discount = no discount. Rows flagged in data_flag column'))
    df['discount_pct']=df.discount_pct.fillna(0)
    m=df.customer_segment.isna(); flag(m,'segment missing'); df['customer_segment']=df.customer_segment.fillna('Unknown')
    log.append(('Missing customer_segment set to "Unknown"',int(m.sum()),'Kept the rows instead of deleting; flagged'))
    m=df.city.isna(); flag(m,'city missing'); df['city']=df.city.fillna('Unknown')
    log.append(('Missing city set to "Unknown"',int(m.sum()),'Kept the rows instead of deleting; flagged'))
    exp=df.city.map(CITY_STATE)
    mm=(exp.notna())&(df.city!='Chandigarh')&(exp!=df.state)
    flag(mm,'city/state mismatch')
    log.append(('City does not belong to the stated state (flagged only)',int(mm.sum()),'NOT changed: cannot tell whether city or state is wrong. Use Region/State for geography; avoid city-level conclusions'))
    df['data_flag']=df.data_flag.str.rstrip('; ')
    df['order_date']=pd.to_datetime(df.order_date)
    return df,log,n0
if __name__=='__main__':
    df,log,n0=clean()
    print(n0,len(df));[print(l) for l in log]
    D=df[df.order_status=='Delivered'].copy()
    D['gross']=D.quantity*D.unit_price_inr; D['rev']=D.gross*(1-D.discount_pct); D['cogs']=D.quantity*D.unit_cost_inr; D['gp']=D.rev-D.cogs
    print('rev',D.rev.sum(),'gp',D.gp.sum(),'margin',D.gp.sum()/D.rev.sum(),'AOV',D.rev.mean(),len(D))
    for k in ['category','product_name','region','customer_segment','payment_method']:
        g=D.groupby(k).agg(o=('rev','size'),rev=('rev','sum'),gp=('gp','sum'));g['m']=g.gp/g.rev;print(g.sort_values('rev',ascending=False).round(3))
    g=D.groupby(D.order_date.dt.month).agg(rev=('rev','sum'),gp=('gp','sum'));print(g.round(0))
    g=D.groupby('discount_pct').agg(o=('rev','size'),rev=('rev','sum'),gp=('gp','sum'),q=('quantity','mean'));g['m']=g.gp/g.rev;print(g.round(3))
    print(df.order_status.value_counts(normalize=True).round(3))
    df['rev']=df.quantity*df.unit_price_inr*(1-df.discount_pct)
    print(df.groupby('order_status').rev.sum().round(0))
    print(df.groupby('payment_method').order_status.value_counts(normalize=True).unstack().round(3))
    print(df.groupby('category').order_status.value_counts(normalize=True).unstack().round(3))
    print(D.groupby('state').rev.sum().sort_values(ascending=False).round(0))
