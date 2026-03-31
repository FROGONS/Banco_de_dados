use sakila;

select COUNT(DISTINCT last_name) from actor;
select last_name from actor group by last_name having Count(*) = 1 order by last_name;
select Count(last_name) from actor;
select COUNT(distinct first_name) from actor;
select COUNT(first_name) from actor where first_name like 'A%';
select COUNT(distinct first_name) from actor where first_name like 'A%';
select country_id from country where country like 'Bra%';
select count(city_id) from city T where T.country_id = (select country_id from country where country like 'Bra%');
select count(city_id) from city T where T.country_id = (select country_id from country where country like 'Bra%');
select city_id, city from city T where T.country_id = (select country_id from country where country like 'Bra%');

--lista 2

select title from film;
select title from film;
select title from film where length < 60;
select customer_id from customer where active = 0;
select count(distinct title) from film;
select AVG(length) as media_duracao from film;
select COUNT(F.film_id), C.name from film_category F inner join category C on F.category_id = C.category_id group by
C.category_id, C.name;
select rating AS classificacao_indicativa, AVG(length) as media from film group by rating;
select COUNT(*) as N_atores from actor;
select count(distinct first_name) as nomes_diferentes from actor;
select count(first_name) as nomes from actor where first_name like 'A%';
select count(distinct first_name) as nomes from actor where first_name like 'A%';
select count(distinct last_name) as nomes from actor;
select MAX(replacement_cost) as custo_maximo, rating as classificacao, count(*) qnt_filmes from film group by rating;
select SUM(replacement_cost) as custo, rating as classificacao, count(*) qnt_filmes from film group by rating;

