create table dbo.dq_failures(
run_id int  identity(1,1) primary key
, run_at  datetime2(0) not null default sysdatetime()
, rule_name varchar(50) not null
, column_name varchar(50) null
, failed_rows int not null
, total_rows int not null
)