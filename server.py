from pathlib import Path
import json, secrets, hashlib
from mcp.server.fastmcp import FastMCP
ROOT=Path(__file__).parent
raw=(ROOT/'registry.json').read_bytes()
cards=json.loads(raw)
assert len(cards)==84 and len({c['id'] for c in cards})==84
mcp=FastMCP('Arcana')
@mcp.tool()
def registry():
    """Return immutable foundational tarot registry and its digest."""
    return {'sha256':hashlib.sha256(raw).hexdigest(),'cards':cards}
@mcp.tool()
def draw():
    """Draw three distinct cards for symbolic reflection, not prediction."""
    return dict(zip(['past','present','emerging'],secrets.SystemRandom().sample(cards,3)))
@mcp.tool()
def artwork(card_ids:list[str], palette:str='emerald'):
    """Create a symbolic artwork brief for an external image generator."""
    if len(card_ids)!=3 or len(set(card_ids))!=3: raise ValueError('Three distinct IDs required')
    if palette not in ('emerald','amethyst','solar'): raise ValueError('Unknown palette')
    lookup={c['id']:c for c in cards}
    selected=[lookup[i] for i in card_ids]
    return {'parents':card_ids,'prompt':f'Layered dimensional tarot artwork, {palette} and gold, concentric sacred geometry, central lantern, three converging archetypes: '+ '; '.join(c['name']+' — '+c['meaning'] for c in selected),'provider':'unconnected','reference_art':['Collision-art-1.png','Collision-art-2.png','Collision-art-3.png']}
if __name__=='__main__': mcp.run(transport='stdio')
