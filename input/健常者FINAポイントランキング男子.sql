select TOP 10 
 氏名, 所属名, 性別, concat(距離,種目) as 種目, ゴール, 
 TRY_CAST(FINAポイント as INT) as FINAPoint
 from v記録ポイント
 where 大会番号= 15 and paraポイント is NULL and 性別='男子'
 order by FINAPoint desc;

