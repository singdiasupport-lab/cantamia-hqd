\pset footer off
\echo '### monthly funnel'
with m as (select generate_series(date_trunc('month', now()) - interval '11 months', date_trunc('month', now()), interval '1 month') as month),
td as (select date_trunc('month', created_at) as month, count(*) n from text_drafts group by 1),
sr as (select date_trunc('month', created_at) as month, count(*) n,
         count(*) filter (where demo_ready_at is not null) demo,
         count(*) filter (where status='ready') ready,
         count(*) filter (where full_access_source='payment') fa_pay,
         count(*) filter (where full_access_source='balance') fa_bal
       from song_requests group by 1),
pr as (select date_trunc('month', created_at) as month, count(*) att,
         count(*) filter (where status='succeeded') ok,
         count(*) filter (where status='succeeded' and purchase_kind='balance_topup') ok_topup,
         sum(amount) filter (where status='succeeded') rev, max(currency) cur
       from payment_requests group by 1)
select to_char(m.month,'YYYY-MM') as month, coalesce(td.n,0) drafts, coalesce(sr.n,0) song_req, coalesce(sr.demo,0) demo_ready,
       coalesce(sr.ready,0) ready, coalesce(sr.fa_pay,0) unlock_paid, coalesce(sr.fa_bal,0) unlock_balance,
       coalesce(pr.att,0) pay_attempts, coalesce(pr.ok,0) pay_ok, coalesce(pr.ok_topup,0) topups, coalesce(pr.rev,0) revenue, pr.cur
from m left join td using(month) left join sr using(month) left join pr using(month) order by 1;

\echo '### buyers & repeat (all time, succeeded payments)'
with p as (
  select coalesce(l.user_id::text, pr.owner_user_id::text, pr.session_id) buyer, pr.created_at, pr.amount
  from payment_requests pr left join public_account_session_links l on l.session_id = pr.session_id
  where pr.status='succeeded'),
b as (select buyer, count(*) n, sum(amount) s, min(created_at) first_at, max(created_at) last_at from p group by 1)
select count(*) buyers, count(*) filter (where n>=2) repeat_buyers,
       round(100.0*count(*) filter (where n>=2)/nullif(count(*),0),1) repeat_pct,
       round(avg(n),2) orders_per_buyer, round(avg(s)) ltv, (select round(avg(amount)) from p) aov,
       round(avg(extract(epoch from last_at-first_at)/86400) filter (where n>=2),1) avg_days_first_to_last
from b;

\echo '### first vs repeat purchases by month'
with p as (
  select coalesce(l.user_id::text, pr.owner_user_id::text, pr.session_id) buyer, pr.created_at, pr.amount,
         row_number() over (partition by coalesce(l.user_id::text, pr.owner_user_id::text, pr.session_id) order by pr.created_at) rn
  from payment_requests pr left join public_account_session_links l on l.session_id = pr.session_id
  where pr.status='succeeded')
select to_char(date_trunc('month',created_at),'YYYY-MM') as month, count(*) filter (where rn=1) first_purch,
       count(*) filter (where rn>1) repeat_purch, sum(amount) filter (where rn=1) rev_first, sum(amount) filter (where rn>1) rev_repeat
from p group by 1 order by 1;

\echo '### tariffs (succeeded)'
select t.id, t.price, t.currency, t.songs_count, count(*) n, sum(pr.amount) rev
from payment_requests pr join tariffs t on t.id=pr.tariff_id where pr.status='succeeded' group by 1,2,3,4 order by n desc;

\echo '### traffic channel (song requests, 90d, via funnel_events)'
with ch as (select distinct on (song_request_id) song_request_id, traffic_channel from funnel_events
            where song_request_id is not null order by song_request_id, occurred_at)
select coalesce(ch.traffic_channel,'(none)') channel, count(*) song_req,
       count(*) filter (where exists (select 1 from payment_requests pr where pr.song_request_id=sr.id and pr.status='succeeded')) paid
from song_requests sr left join ch on ch.song_request_id=sr.id
where sr.created_at > now() - interval '90 days' group by 1 order by 2 desc;
