from pathlib import Path
import json
out = Path('.release/mock_registry/publish_attempt.json')
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(json.dumps({'attempt': True, 'registry': 'local-staging', 'package': 'r046-release-candidate'}, indent=2) + '\n')
print('R046 local staging publish recorded')
