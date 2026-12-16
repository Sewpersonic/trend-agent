"""Koppeling met het OEFENACCOUNT (demo) van Trading 212. Alleen nepgeld.

Veiligheid (niet uit te zetten in de code):
- Alleen het demo-adres https://demo.trading212.com wordt ooit gebruikt; het echte adres (live) wordt geweigerd.
- Alleen als PAPER_TRADING=true.
- De sleutel komt uit de GitHub-geheimen T212_DEMO_KEY en T212_DEMO_SECRET (nooit in de code of de chat).
- Geen hefboom, geen short: er wordt nooit meer verkocht dan het oefenaccount bezit.
- Hooguit MAX_ORDERS orders per ronde en hooguit MAX_ORDER_EUR per order.
- Kill switch aan of orders uit in config/broker.json: dan alleen kijken, niets plaatsen.

Wat het doet: het oefenaccount volgt de trend-agent. Het verschil tussen wat de trend-agent volgens zijn eigen
boekhouding bezit en wat er in het oefenaccount staat, wordt met marktorders rechtgezet.
Lukt iets niet (geen sleutel, storing), dan gebeurt er niets en staat de reden in state/broker.json.
"""

from __future__ import annotations

import base64
import http.client
import json
import math
import os
import time
import urllib.error
import urllib.request
from datetime import datetime, timezone
from pathlib import Path

DEMO_BASE = "https://demo.trading212.com/api/v0"
MAX_ORDERS = 14         # 8 plekken + rest-ETF: bij een herverdeling kunnen er veel tegelijk nodig zijn
MAX_ORDER_EUR = 3000.0  # trend-agent zet hooguit ~25% van €10.000 in één aandeel
# Grove omrekening naar euro voor de ordergrens (alleen voor de veiligheidsgrens, niet voor de boekhouding).
FX_NAAR_EUR = {"EUR": 1.0, "USD": 0.95, "GBP": 1.2, "GBX": 0.012, "CHF": 1.05}

# Yahoo-beurssuffix -> mogelijke Trading 212-tickerletter (bv. ASML.AS -> ASMLa_EQ). Wordt gecontroleerd met de
# instrumentenlijst van Trading 212; alleen een ticker die daar echt bestaat wordt gebruikt.
SUFFIX = {"AS": ["a"], "DE": ["d"], "PA": ["p"], "MI": ["m"], "MC": ["e"], "L": ["l"], "SW": ["z"], "BR": ["b"], "HE": ["h"]}


class BrokerError(RuntimeError):
    def __init__(self, msg: str, onzeker: bool = False):
        super().__init__(msg)
        self.onzeker = onzeker  # True: een order kan wel of niet zijn aangekomen


class T212Demo:
    def __init__(self, key: str | None = None, secret: str | None = None, base: str = DEMO_BASE,
                 opener=None, sleep=time.sleep):
        if not base.startswith("https://demo.trading212.com/"):
            raise BrokerError("Alleen het oefenaccount (demo.trading212.com) is toegestaan.")
        if os.environ.get("PAPER_TRADING", "").lower() != "true":
            raise BrokerError("PAPER_TRADING staat niet op true; de koppeling doet niets.")
        key = key if key is not None else os.environ.get("T212_DEMO_KEY", "")
        secret = secret if secret is not None else os.environ.get("T212_DEMO_SECRET", "")
        if not key:
            raise BrokerError("Geen sleutel gevonden (GitHub-geheim T212_DEMO_KEY ontbreekt).")
        # Nieuwe sleutels: sleutel + geheime code als Basic-auth. Oude sleutels: alleen de sleutel.
        self._auth = ("Basic " + base64.b64encode(f"{key}:{secret}".encode()).decode()) if secret else key
        self.base = base
        self._open = opener or urllib.request.urlopen
        self._sleep = sleep

    def _req(self, method: str, path: str, body: dict | None = None):
        data = json.dumps(body).encode() if body is not None else None
        for poging in range(3):
            req = urllib.request.Request(self.base + path, data=data, method=method,
                                         headers={"Authorization": self._auth, "Content-Type": "application/json",
                                                  "Accept": "application/json"})
            try:
                with self._open(req, timeout=30) as r:
                    raw = r.read()
                    return json.loads(raw) if raw else None
            except urllib.error.HTTPError as e:
                if e.code in (408, 500, 502, 503, 504) and method != "GET":
                    raise BrokerError(f"HTTP {e.code} bij {method} {path}: onbekend of de order is aangekomen.", onzeker=True) from None
                if e.code == 429 and poging < 2:
                    self._sleep(6 if "instruments" not in path else 55)
                    continue
                detail = ""
                try:
                    detail = e.read().decode()[:300]
                except Exception:  # noqa: BLE001
                    pass
                uitleg = {401: "sleutel of geheime code klopt niet", 403: "de sleutel mist een recht",
                          404: "niet gevonden"}.get(e.code, "fout bij Trading 212")
                raise BrokerError(f"HTTP {e.code} ({uitleg}) bij {method} {path}. {detail}".strip()) from None
            except urllib.error.URLError as e:
                raise BrokerError(f"Trading 212 niet bereikbaar: {e.reason}", onzeker=method != "GET") from None
            except (OSError, ValueError, http.client.HTTPException) as e:  # time-out, afgebroken antwoord, kapotte JSON
                raise BrokerError(f"Geen goed antwoord van Trading 212 ({type(e).__name__}).", onzeker=method != "GET") from None
        raise BrokerError("Te veel verzoeken achter elkaar (rate limit).")

    def summary(self) -> dict:
        r = self._req("GET", "/equity/account/summary") or {}
        if not isinstance(r, dict):
            raise BrokerError("Onverwacht antwoord op de accountgegevens.")
        return r

    def positions(self) -> list[dict]:
        return _items(self._req("GET", "/equity/positions"), "posities")

    def open_orders(self) -> list[dict]:
        return _items(self._req("GET", "/equity/orders"), "openstaande orders")

    def instruments(self) -> list[dict]:
        return _items(self._req("GET", "/equity/metadata/instruments"), "instrumenten")

    def market_order(self, ticker: str, quantity: float) -> dict:
        return self._req("POST", "/equity/orders/market", {"ticker": ticker, "quantity": quantity}) or {}

    def cancel_order(self, order_id) -> None:
        self._req("DELETE", f"/equity/orders/{order_id}")


def _items(r, wat: str) -> list[dict]:
    """Accepteer een lijst of {"items": [...]}; al het andere is een fout (dan geen orders)."""
    if r is None:
        return []
    if isinstance(r, dict) and isinstance(r.get("items"), list):
        r = r["items"]
    if not isinstance(r, list) or not all(isinstance(x, dict) for x in r):
        raise BrokerError(f"Onverwachte vorm van de {wat} van Trading 212; voor de zekerheid niets gedaan.")
    return r


def _tq(x: dict, wat: str) -> tuple[str, float]:
    """Ticker en aantal uit een positie of order, in beide vormen (plat of onder 'instrument')."""
    t = x.get("ticker") or (x.get("instrument") or {}).get("ticker")
    q = x.get("quantity", x.get("qty"))
    if not t or q is None:
        raise BrokerError(f"Een {wat} van Trading 212 mist ticker of aantal; voor de zekerheid niets gedaan.")
    return t, float(q)


def map_ticker(yahoo: str, currency: str, instruments: list[dict]) -> str | None:
    """Yahoo-ticker (MSFT, SAP.DE, SHELL.AS) -> Trading 212-ticker, alleen als die in de instrumentenlijst staat."""
    known = {i.get("ticker"): i for i in instruments}
    base, _, suf = yahoo.partition(".")
    base = base.replace("-", "_")
    cands = [f"{base}_US_EQ"] if not suf else [f"{base}{s}_EQ" for s in SUFFIX.get(suf, [])]
    for c in cands:
        i = known.get(c)
        if i and (not currency or i.get("currencyCode") in (currency, None)):
            return c
    # Terugval: zelfde korte naam en valuta, alleen als er precies één is.
    same = [i for i in instruments if i.get("shortName") == base and i.get("currencyCode") == currency
            and i.get("type") in ("STOCK", "ETF", None)]
    return same[0]["ticker"] if len(same) == 1 else None


def plan_orders(target: dict[str, dict], filled: dict[str, float], pending: dict[str, list[dict]] | None = None) -> list[dict]:
    """Welke orders zijn nodig om het oefenaccount gelijk te zetten met de trend-agent.

    - Nooit short: verkopen alleen tot wat echt in het account staat (uitgevoerd, niet onderweg).
    - Staat er voor een aandeel nog een order open, dan geen nieuwe order: eerst afwachten. Wil de bot het aandeel
      niet meer, dan wordt een openstaande koop ingetrokken.
    - Verkopen eerst, dan kopen.
    """
    pending = pending or {}
    orders = []
    for t212, info in target.items():
        have = filled.get(t212, 0.0)
        open_ = pending.get(t212, [])
        if open_:
            open_buys = [o for o in open_ if float(o.get("quantity") or 0) > 0]
            if info["qty"] <= have and open_buys:
                for o in open_buys:
                    orders.append({"ticker": t212, "yahoo": info["yahoo"], "actie": "intrekken", "order_id": o.get("id"),
                                   "quantity": 0.0, "waarde_eur": 0.0})
            continue
        diff = round(info["qty"] - have, 6)
        if abs(diff) < 1e-9:
            continue
        if diff < 0:
            diff = -min(-diff, have)
            if abs(diff) < 1e-9:
                continue
        orders.append({"ticker": t212, "yahoo": info["yahoo"], "actie": "koop" if diff > 0 else "verkoop", "quantity": diff,
                       "waarde_eur": round(abs(diff) * info["prijs"] * info.get("fx", FX_NAAR_EUR.get(info["valuta"], 1.0)), 2)})
    return sorted(orders, key=lambda o: {"intrekken": 0, "verkoop": 1, "koop": 2}[o["actie"]])


def _instruments(client: T212Demo, state_dir: Path) -> list[dict]:
    """Instrumentenlijst, één keer per dag opgehaald (Trading 212 staat maar 1 verzoek per 50 seconden toe)."""
    cache = state_dir / "t212_instrumenten.json"
    try:
        c = json.loads(cache.read_text(encoding="utf-8"))
        if c.get("dag") == datetime.now(timezone.utc).date().isoformat() and c.get("items"):
            return c["items"]
    except (OSError, ValueError):
        pass
    items = client.instruments()
    keep = [{k: i.get(k) for k in ("ticker", "currencyCode", "shortName", "type", "name")} for i in items]
    try:
        cache.write_text(json.dumps({"dag": datetime.now(timezone.utc).date().isoformat(), "items": keep}), encoding="utf-8")
    except OSError:
        pass
    return keep


def bewaker_wacht(state_dir: Path, bot_pos: dict) -> set[str]:
    """Aandelen (Yahoo-tickers) die de bewaker verkocht op een dag waarvan de trend-agent het slot nog niet zag."""
    try:
        bw = json.loads((state_dir / "bewaker.json").read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return set()
    uit = set()
    for ronde in (bw.get("geschiedenis") or []) + [bw]:
        dag = str(ronde.get("tijd") or "")[:10]
        for v in ronde.get("verkocht") or []:
            y = v.get("ticker")
            pos = bot_pos.get(y)
            if y and pos and dag and str(pos.get("last_checked") or "") < dag:
                uit.add(y)
    return uit


def doel_aantal(qty: float, schaal: float, heel: bool = False) -> float:
    """Hoeveel het oefenaccount van een aandeel hoort te hebben: het aantal van de trend-agent maal de schaal,
    naar beneden afgerond op 2 decimalen (stukjes van een aandeel), of op hele aandelen als dat aandeel geen stukjes kent."""
    x = qty * schaal
    return float(math.floor(x + 1e-9)) if heel else math.floor(x * 100 + 1e-6) / 100


def sync(state_dir: Path, client: T212Demo, orders_aan: bool, kill_active: bool, managed: set[str] | None = None,
         verslag: dict | None = None, handmatig: dict | None = None, schaal: float = 1.0) -> dict:
    """Vergelijk en zet gelijk. Schrijft in 'verslag' (ook als het halverwege misgaat blijft bewaard wat er al gebeurde)."""
    now = datetime.now(timezone.utc).isoformat(timespec="seconds")
    port = json.loads((state_dir / "portfolio.json").read_text(encoding="utf-8"))
    bot_pos = port.get("positions", {})
    if verslag is None:
        verslag = {}
    verslag.update({"tijd": now, "status": "ok", "reden": "", "orders": [], "niet_gekoppeld": []})
    managed = set(managed or set())
    verslag["managed"] = sorted(managed)

    # Eerst openstaande orders, dan posities: een order die er tussendoor wordt uitgevoerd telt dan dubbel
    # (dus eerder te weinig dan te veel kopen), nooit nul keer.
    pend_raw = client.open_orders()
    positions = client.positions()
    summ = client.summary()
    instruments = _instruments(client, state_dir)
    # Het accountnummer bewaren we niet (de repository kan openbaar zijn); alleen de bedragen.
    verslag["account"] = {k: v for k, v in (summ or {}).items() if k != "id"} if isinstance(summ, dict) else summ
    verslag["posities"] = positions
    filled: dict[str, float] = {}
    for p in positions:
        t, q = _tq(p, "positie")
        filled[t] = filled.get(t, 0.0) + q
    pending: dict[str, list[dict]] = {}
    verslag["open_orders"] = []
    for o in pend_raw:
        t, q = _tq(o, "order")
        done = float(o.get("filledQuantity") or 0)
        rest = q - done if q > 0 else q + abs(done)
        pending.setdefault(t, []).append({"id": o.get("id"), "quantity": rest})
        verslag["open_orders"].append({"ticker": t, "quantity": rest, "status": o.get("status")})

    # Aandelen die bij Trading 212 geen stukjes kennen (eerder geweigerd): dan hele aandelen.
    heel_pad = state_dir / "t212_heel.json"
    try:
        heel = set(json.loads(heel_pad.read_text(encoding="utf-8")))
    except (OSError, ValueError):
        heel = set()
    verslag["schaal"] = schaal
    target: dict[str, dict] = {}
    for y, p in bot_pos.items():
        t = map_ticker(y, p.get("currency", ""), instruments)
        if not t:
            verslag["niet_gekoppeld"].append(y)
            continue
        verslag.setdefault("koppeling", {})[y] = t
        target[t] = {"yahoo": y, "qty": doel_aantal(float(p["qty"]), schaal, t in heel), "prijs": float(p.get("highest_close") or p.get("entry_price") or 0),
                     "valuta": p.get("currency", "EUR"), "fx": float(p.get("entry_fx") or FX_NAAR_EUR.get(p.get("currency", "EUR"), 1.0))}
    # Geld van de trend-agent dat in een brede ETF geparkeerd staat: het oefenaccount doet dat ook na.
    gq, gt = float(port.get("geparkeerd_qty") or 0), port.get("geparkeerd_ticker") or ""
    if gq > 0 and gt:
        t = map_ticker(gt, port.get("geparkeerd_valuta", "EUR"), instruments)
        if t:
            verslag.setdefault("koppeling", {})[gt] = t
            extra = doel_aantal(gq, schaal, t in heel)
            if t in target:
                target[t]["qty"] += extra
            else:
                target[t] = {"yahoo": gt, "qty": extra, "prijs": float(port.get("geparkeerd_kosten", 0)) / gq,
                             "valuta": port.get("geparkeerd_valuta", "EUR"), "fx": 1.0}
        else:
            verslag["niet_gekoppeld"].append(gt)
    # Handmatige orders van de mens tellen mee, zodat gelijkzetten ze niet terugdraait.
    for t, h in (handmatig or {}).items():
        if t in target:
            target[t]["qty"] = max(0.0, target[t]["qty"] + float(h.get("qty", 0)))
        elif float(h.get("qty", 0)) > 0:
            target[t] = {"yahoo": h.get("yahoo", t), "qty": float(h["qty"]), "prijs": 0.0, "valuta": "EUR", "fx": 1.0}
    verslag["handmatig"] = handmatig or {}
    for t in managed:
        if t not in target and (filled.get(t, 0) > 0 or pending.get(t)):
            target[t] = {"yahoo": t, "qty": 0.0, "prijs": 0.0, "valuta": "EUR", "fx": 1.0}

    # Wat de bewaker overdag op de stop-loss verkocht, kopen we niet meteen terug: de trend-agent kijkt pas na het
    # slot van die dag. Anders koopt een ronde overdag het terug en verkoopt de bewaker het meteen weer (dubbele kosten).
    terug = bewaker_wacht(state_dir, bot_pos)
    for y, t in (verslag.get("koppeling") or {}).items():
        if y in terug and t in target and target[t]["qty"] > filled.get(t, 0.0):
            target[t]["qty"] = filled.get(t, 0.0)
            verslag.setdefault("bewaker_wacht", []).append(y)

    plan = plan_orders(target, filled, pending)
    verslag["plan"] = plan
    wacht = [t for t in target if pending.get(t)]
    if wacht:
        verslag["wacht_op"] = wacht
    if kill_active:
        verslag.update(status="alleen kijken", reden="De kill switch staat aan: er worden geen orders geplaatst.")
        return verslag
    if not orders_aan:
        verslag.update(status="alleen kijken", reden="Orders staan uit in config/broker.json.")
        return verslag
    gedaan = 0
    for o in plan:
        if gedaan >= MAX_ORDERS:
            verslag["reden"] = f"Meer dan {MAX_ORDERS} orders nodig; de rest volgt in de volgende ronde."
            break
        if o["actie"] == "koop" and o["waarde_eur"] > MAX_ORDER_EUR:
            # Te groot voor één order: nu een deel tot de grens, de rest in een volgende ronde.
            per_stuk = o["waarde_eur"] / o["quantity"] if o["quantity"] else 0
            deel = math.floor(MAX_ORDER_EUR / per_stuk) if per_stuk else 0
            if deel < 1:
                verslag["orders"].append({**o, "uitkomst": "overgeslagen", "reden": f"boven de grens van €{MAX_ORDER_EUR:.0f}"})
                continue
            o = {**o, "quantity": float(deel), "waarde_eur": round(deel * per_stuk, 2),
                 "reden": f"in delen (hooguit €{MAX_ORDER_EUR:.0f} per order)"}
        if o["actie"] == "koop":
            managed.add(o["ticker"])  # vóór de order vastleggen: ook bij een time-out weet hij later dat dit van ons is
            verslag["managed"] = sorted(managed)
        try:
            if o["actie"] == "intrekken":
                client.cancel_order(o["order_id"])
                verslag["orders"].append({**o, "uitkomst": "ingetrokken"})
            else:
                try:
                    r = client.market_order(o["ticker"], o["quantity"])
                except BrokerError as e1:
                    # Geweigerd met een stukje aandeel? Dan dit aandeel voortaan in hele aandelen.
                    hele = float(math.floor(abs(o["quantity"]))) * (1 if o["quantity"] > 0 else -1)
                    if e1.onzeker or abs(o["quantity"]) == abs(hele) or o["actie"] != "koop":
                        raise
                    heel.add(o["ticker"])
                    try:
                        heel_pad.write_text(json.dumps(sorted(heel)), encoding="utf-8")
                    except OSError:
                        pass
                    if abs(hele) < 1:
                        raise
                    o = {**o, "quantity": hele, "reden": "in hele aandelen (stukjes geweigerd)"}
                    r = client.market_order(o["ticker"], o["quantity"])
                verslag["orders"].append({**o, "uitkomst": "geplaatst", "antwoord": r})
            gedaan += 1
        except BrokerError as e:
            verslag["orders"].append({**o, "uitkomst": "mislukt" if not e.onzeker else "onzeker", "reden": str(e)})
            verslag["status"] = "deels mislukt"
            if e.onzeker:
                verslag["reden"] = "Onzeker of een order is aangekomen; voor de zekerheid deze ronde gestopt. De volgende ronde kijkt eerst wat er echt staat."
                break
    return verslag


def run(state_dir: Path, config_path: Path, check_only: bool = False, client: T212Demo | None = None,
        save_state: bool = True) -> dict:
    from .core.kill_switch import KillSwitch
    out_path = state_dir / "broker.json"
    try:
        prev = json.loads(out_path.read_text(encoding="utf-8")) if out_path.exists() else {}
    except ValueError:
        prev = {}
    verslag: dict = {}
    try:
        cfg = json.loads(config_path.read_text(encoding="utf-8")) if config_path.exists() else {}
        client = client or T212Demo()
        kill = KillSwitch(state_dir / "kill_switch.json").is_active()
        sync(state_dir, client, orders_aan=bool(cfg.get("orders_aan")) and not check_only,
             kill_active=kill, managed=set(prev.get("managed", [])), verslag=verslag,
             handmatig=prev.get("handmatig", {}), schaal=float(cfg.get("schaal", 1.0)))
        if check_only and verslag["status"] == "alleen kijken" and cfg.get("orders_aan"):
            verslag["reden"] = "Alleen gecontroleerd: geen orders geplaatst."
    except Exception as e:  # noqa: BLE001 - elk probleem: verslag schrijven, niets meer doen
        # Wat er al gebeurde (orders, managed) blijft in 'verslag' staan.
        verslag.update({"tijd": verslag.get("tijd") or datetime.now(timezone.utc).isoformat(timespec="seconds"),
                        "status": "fout",
                        "reden": str(e) if isinstance(e, BrokerError) else f"Onverwachte fout: {type(e).__name__}: {e}"})
        verslag.setdefault("orders", [])
        verslag["managed"] = sorted(set(verslag.get("managed", [])) | set(prev.get("managed", [])))
        for k in ("account", "posities", "open_orders", "koppeling"):
            if k not in verslag and k in prev:
                verslag[k] = prev[k]
    verslag.setdefault("managed", prev.get("managed", []))
    verslag["handmatig"] = prev.get("handmatig", {})
    hist = prev.get("geschiedenis", [])
    if verslag.get("orders") or verslag["status"] in ("fout", "deels mislukt") or not hist:
        hist.append({"tijd": verslag["tijd"], "status": verslag["status"], "reden": verslag.get("reden", ""),
                     "orders": [{k: o.get(k) for k in ("ticker", "quantity", "actie", "waarde_eur", "uitkomst", "reden")}
                                for o in verslag.get("orders", [])]})
    verslag["geschiedenis"] = hist[-60:]
    if save_state:
        out_path.write_text(json.dumps(verslag, ensure_ascii=False, indent=1, default=str), encoding="utf-8")
    return verslag


def find_instrument(aandeel: str):
    """Zoek een aandeel uit de lijst die de bots kennen of de volglijst: op Yahoo-ticker (ASML.AS),
    ticker zonder beurs (ASML) of naam."""
    from .universe import BY_TICKER
    q = aandeel.strip().lower()
    if not q:
        return None
    known = dict(BY_TICKER)
    try:
        from .volglijst import load
        known.update({i.ticker: i for i in load(Path("config/volglijst.json"))})
    except (OSError, ValueError):
        pass
    for t, i in known.items():
        if q in (t.lower(), t.split(".")[0].lower(), i.name.lower()):
            return i
    hits = [i for i in known.values() if q in i.name.lower()]
    return hits[0] if len(hits) == 1 else None


def manual(state_dir: Path, side: str, aandeel: str, aantal: str, client: T212Demo | None = None,
           price_eur=None) -> dict:
    """Handmatige order in het OEFENACCOUNT, door de mens gestart (workflow 'broker').

    Veilig: alleen aandelen die de bots kennen, hooguit MAX_ORDER_EUR, nooit meer verkopen dan er staat,
    kopen niet als de kill switch aan staat. Het oefenaccount onthoudt de handmatige aantallen, zodat het gelijkzetten
    met de trend-agent ze niet terugdraait.
    """
    from .core.kill_switch import KillSwitch
    out_path = state_dir / "broker.json"
    try:
        prev = json.loads(out_path.read_text(encoding="utf-8")) if out_path.exists() else {}
    except ValueError:
        prev = {}
    now = datetime.now(timezone.utc).isoformat(timespec="seconds")
    entry = {"tijd": now, "status": "ok", "reden": "", "orders": []}
    try:
        if side not in ("koop", "verkoop"):
            raise BrokerError("Kies 'handmatig kopen' of 'handmatig verkopen'.")
        if not str(aandeel).strip():
            raise BrokerError("Geen aandeel ingevuld. Vul bij 'aandeel' bijvoorbeeld ASML of Shell in.")
        if not str(aantal).strip():
            raise BrokerError("Geen aantal ingevuld. Vul bij 'aantal' in hoeveel aandelen.")
        try:
            qty = float(str(aantal).replace(",", "."))
        except ValueError:
            raise BrokerError(f"Aantal '{aantal}' is geen getal.") from None
        if not (0 < qty <= 10000):
            raise BrokerError("Aantal moet groter dan 0 zijn.")
        inst = find_instrument(aandeel)
        if not inst:
            raise BrokerError(f"'{aandeel}' staat niet in de lijst met aandelen die de bots kennen.")
        if inst.kind == "CRYPTO":
            raise BrokerError("Crypto kan niet in het Invest-oefenaccount van Trading 212.")
        if side == "koop" and KillSwitch(state_dir / "kill_switch.json").is_active():
            raise BrokerError("De kill switch staat aan: geen aankopen.")
        client = client or T212Demo()
        t212 = map_ticker(inst.ticker, inst.currency, _instruments(client, state_dir))
        if not t212:
            raise BrokerError(f"{inst.name} is niet te koop bij Trading 212 (bijvoorbeeld een Amerikaanse ETF).")
        filled = {}
        for p in client.positions():
            t, q = _tq(p, "positie")
            filled[t] = filled.get(t, 0.0) + q
        if any(_tq(o, "order")[0] == t212 for o in client.open_orders()):
            raise BrokerError(f"Er staat al een order open voor {inst.name}; wacht tot die is uitgevoerd.")
        if side == "verkoop":
            if filled.get(t212, 0.0) <= 0:
                raise BrokerError(f"Er staat geen {inst.name} in het oefenaccount.")
            qty = min(qty, filled[t212])   # nooit short
        if price_eur is None:
            from .data import YahooProvider
            yp = YahooProvider()
            close = yp.history(inst, 10)[-1].close
            fx = yp.usd_to_eur() if inst.currency == "USD" else 1.0
            price_eur = close * fx
        waarde = round(qty * price_eur, 2)
        if side == "koop" and waarde > MAX_ORDER_EUR:
            raise BrokerError(f"Ongeveer €{waarde:.0f} is meer dan de grens van €{MAX_ORDER_EUR:.0f} per order.")
        q = qty if side == "koop" else -qty
        try:
            r = client.market_order(t212, q)
            uitkomst = "geplaatst"
        except BrokerError as e:
            r, uitkomst = None, ("onzeker" if e.onzeker else "mislukt")
            entry["status"], entry["reden"] = "deels mislukt", str(e)
        entry["orders"].append({"ticker": t212, "quantity": q, "actie": "handmatig " + side, "waarde_eur": waarde,
                                "uitkomst": uitkomst, "reden": entry["reden"]})
        if uitkomst != "mislukt":
            hand = prev.get("handmatig", {})
            h = hand.get(t212, {"yahoo": inst.ticker, "qty": 0.0})
            h["qty"] = round(h["qty"] + q, 6)
            hand[t212] = h
            prev["handmatig"] = hand
        entry["antwoord"] = r
    except BrokerError as e:
        # Een order die niet mag (verkeerd aandeel, te groot, kill switch) is geen storing: 'geweigerd', met de reden.
        entry.update(status="geweigerd", reden=str(e))
        entry["orders"].append({"ticker": aandeel, "quantity": None, "actie": "handmatig " + side, "waarde_eur": None,
                                "uitkomst": "geweigerd", "reden": str(e)})
    except Exception as e:  # noqa: BLE001
        entry.update(status="fout", reden=f"Onverwachte fout: {type(e).__name__}: {e}")
    hist = prev.get("geschiedenis", [])
    hist.append({k: entry[k] for k in ("tijd", "status", "reden")} | {"orders": entry["orders"]})
    prev["geschiedenis"] = hist[-60:]
    out_path.write_text(json.dumps(prev, ensure_ascii=False, indent=1, default=str), encoding="utf-8")
    return entry
