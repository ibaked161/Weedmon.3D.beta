-- Weedmon 3D-Beta: Rangliste und Cloud-Spielstand (Supabase-Projekt "pixel-slay").
-- Eigene Tabellen, damit sich Beta und Hauptspiel weder Codes noch Punkte teilen.
-- Die Tabellen sind nicht direkt erreichbar, nur über die Funktionen unten.
-- Mitbenutzt werden nur die Hilfsfunktionen mw_clean_name, ps_name_bad und mw_origin_hash.

create table public.w3_leaderboard (
  player_id uuid primary key, secret_hash text not null, name text not null,
  caught integer not null default 0, fights integer not null default 0,
  wins integer not null default 0, species integer not null default 0,
  created_at timestamptz not null default now(), updated_at timestamptz not null default now(),
  origin_hash text
);
alter table public.w3_leaderboard enable row level security;
revoke all on public.w3_leaderboard from anon, authenticated;
create unique index w3_leaderboard_name_idx on public.w3_leaderboard (lower(name));
create index w3_leaderboard_origin_idx on public.w3_leaderboard (origin_hash, created_at);

create table public.w3_saves (
  key_hash text primary key,  -- nur der Hash des Codes, nie der Code selbst
  data jsonb not null, rev integer not null default 1, dev text not null default '',
  created_at timestamptz not null default now(), updated_at timestamptz not null default now(),
  origin_hash text
);
alter table public.w3_saves enable row level security;
revoke all on public.w3_saves from anon, authenticated;
create index w3_saves_origin_idx on public.w3_saves (origin_hash, created_at);

create function public.w3_submit(p_player uuid, p_secret text, p_name text, p_caught integer, p_fights integer, p_wins integer, p_species integer)
returns void language plpgsql security definer set search_path = public, extensions as $$
declare
  r public.w3_leaderboard; n text := public.mw_clean_name(p_name); ohash text; secs double precision;
  h text := encode(extensions.digest(coalesce(p_secret, ''), 'sha256'), 'hex');
  f int; c int; w int; s int;
begin
  if p_player is null or char_length(coalesce(p_secret, '')) < 20 then raise exception 'Ungültiger Schlüssel'; end if;
  if p_caught is null or p_fights is null or p_wins is null or p_species is null
     or least(p_caught, p_fights, p_wins, p_species) < 0 then raise exception 'Ungültige Werte'; end if;
  select * into r from public.w3_leaderboard where player_id = p_player for update;
  if not found then
    if char_length(n) < 2 then raise exception 'Name zu kurz'; end if;
    if public.ps_name_bad(p_name) or public.ps_name_bad(n) then raise exception 'Name nicht erlaubt'; end if;
    perform pg_advisory_xact_lock(hashtext('w3-name:' || lower(n)));
    if exists (select 1 from public.w3_leaderboard where lower(name) = lower(n)) then raise exception 'Name schon vergeben'; end if;
    ohash := public.mw_origin_hash('w3-rank');
    if ohash is not null and (select count(*) from public.w3_leaderboard
        where origin_hash = ohash and created_at > now() - interval '1 day') >= 5 then
      raise exception 'Zu viele neue Spieler von diesem Anschluss';
    end if;
    f := least(p_fights, 1500); c := least(p_caught, f, 500);
    insert into public.w3_leaderboard (player_id, secret_hash, name, caught, fights, wins, species, origin_hash)
    values (p_player, h, n, c, f, least(p_wins, f), least(p_species, 200), ohash);
    return;
  end if;
  if r.secret_hash <> h then raise exception 'Falscher Schlüssel'; end if;
  secs := extract(epoch from now() - r.updated_at);
  if secs < 10 then return; end if;
  -- Unplausible Sprünge kappen: höchstens ein Kampf pro drei Sekunden.
  f := greatest(r.fights, least(p_fights, r.fights::bigint + 3 + floor(secs / 3)::bigint))::int;
  c := greatest(r.caught, least(p_caught, r.caught::bigint + 2 + floor(secs / 5)::bigint, f))::int;
  w := greatest(r.wins, least(p_wins, f));
  s := greatest(r.species, least(p_species, 200));
  update public.w3_leaderboard set caught = c, fights = f, wins = w, species = s, updated_at = now() where player_id = p_player;
end; $$;

create function public.w3_top(p_sort text default 'fights', p_limit integer default 50)
returns table (name text, caught integer, fights integer, wins integer, species integer)
language sql stable security definer set search_path = public as $$
  select l.name, l.caught, l.fights, l.wins, l.species from public.w3_leaderboard l
  order by case p_sort when 'caught' then l.caught when 'species' then l.species else l.fights end desc,
           case p_sort when 'caught' then l.fights else l.caught end desc, l.created_at
  limit least(greatest(coalesce(p_limit, 50), 1), 100);
$$;

create function public.w3_rank(p_player uuid, p_sort text default 'fights') returns integer
language sql stable security definer set search_path = public as $$
  select r.n::int from (select player_id, row_number() over (
    order by case p_sort when 'caught' then caught when 'species' then species else fights end desc,
             case p_sort when 'caught' then fights else caught end desc, created_at) as n
    from public.w3_leaderboard) r where r.player_id = p_player;
$$;

create function public.w3_cloud_save(p_code text, p_data jsonb, p_dev text, p_base integer, p_force boolean default false)
returns jsonb language plpgsql security definer set search_path = public, extensions as $$
declare r public.w3_saves; ohash text; d text := left(coalesce(p_dev, ''), 40); h text;
begin
  if p_code is null or p_code !~ '^[A-Z2-9]{4}(-[A-Z2-9]{4}){3}$' then raise exception 'Ungültiger Code'; end if;
  if p_data is null or jsonb_typeof(p_data) <> 'object' or p_data ->> 'version' is distinct from '1'
     or pg_column_size(p_data) > 500000 then raise exception 'Ungültiger Spielstand'; end if;
  h := encode(extensions.digest('w3-cloud:' || p_code, 'sha256'), 'hex');
  select * into r from public.w3_saves where key_hash = h for update;
  if not found then
    ohash := public.mw_origin_hash('w3-cloud');
    if ohash is not null and (select count(*) from public.w3_saves
        where origin_hash = ohash and created_at > now() - interval '1 day') >= 10 then
      raise exception 'Zu viele neue Cloud-Speicher von diesem Anschluss';
    end if;
    insert into public.w3_saves (key_hash, data, dev, origin_hash) values (h, p_data, d, ohash);
    return jsonb_build_object('rev', 1);
  end if;
  if not coalesce(p_force, false) then
    if r.dev <> d and r.rev > coalesce(p_base, 0) then
      return jsonb_build_object('conflict', true, 'rev', r.rev, 'updated', r.updated_at);
    end if;
    if r.updated_at > now() - interval '5 seconds' then return jsonb_build_object('skipped', true, 'rev', r.rev); end if;
  end if;
  update public.w3_saves set data = p_data, dev = d, rev = r.rev + 1, updated_at = now() where key_hash = h;
  return jsonb_build_object('rev', r.rev + 1);
end; $$;

create function public.w3_cloud_info(p_code text) returns jsonb
language sql stable security definer set search_path = public, extensions as $$
  select jsonb_build_object('rev', rev, 'dev', dev, 'updated', updated_at) from public.w3_saves
  where key_hash = encode(extensions.digest('w3-cloud:' || p_code, 'sha256'), 'hex');
$$;

create function public.w3_cloud_load(p_code text) returns jsonb
language sql stable security definer set search_path = public, extensions as $$
  select jsonb_build_object('data', data, 'rev', rev, 'updated', updated_at) from public.w3_saves
  where key_hash = encode(extensions.digest('w3-cloud:' || p_code, 'sha256'), 'hex');
$$;

revoke execute on function public.w3_submit(uuid, text, text, integer, integer, integer, integer), public.w3_top(text, integer),
  public.w3_rank(uuid, text), public.w3_cloud_save(text, jsonb, text, integer, boolean), public.w3_cloud_info(text), public.w3_cloud_load(text) from public;
grant execute on function public.w3_submit(uuid, text, text, integer, integer, integer, integer), public.w3_top(text, integer),
  public.w3_rank(uuid, text), public.w3_cloud_save(text, jsonb, text, integer, boolean), public.w3_cloud_info(text), public.w3_cloud_load(text) to anon, authenticated;
