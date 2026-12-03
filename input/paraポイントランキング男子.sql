select TOP 10
 氏名, 所属名, 性別, concat(距離,種目) as 種目, ゴール, 
  paraポイント 
 from v記録ポイント
 where 大会番号= 15 and paraポイント is not NULL and 性別='男子'
 order by paraポイント desc;

