"""Offline regression tests for the KNVB compatibility patch."""

import numpy as np
import pandas as pd
import pandera.errors
import pytest
from socceraction.data.schema import TeamSchema
from socceraction.spadl import config
from socceraction.xthreat import ExpectedThreat


def test_team_schema_validates_and_rejects_missing_column() -> None:
    """The migrated Pandera model validates data and rejects missing fields."""
    teams = pd.DataFrame({"team_id": [1], "team_name": ["Example"]})
    assert len(TeamSchema.validate(teams)) == 1
    with pytest.raises(pandera.errors.SchemaError):
        TeamSchema.validate(teams.drop(columns="team_name"))


def test_xt_rate_uses_nan_for_non_move_actions() -> None:
    """A synthetic xT surface rates successful moves and leaves shots as NaN."""
    model = ExpectedThreat(l=2, w=1)
    model.xT = np.array([[0.1, 0.3]])
    actions = pd.DataFrame(
        {
            "type_id": [config.actiontypes.index("pass"), config.actiontypes.index("shot")],
            "result_id": [config.results.index("success")] * 2,
            "start_x": [10.0, 10.0],
            "start_y": [10.0, 10.0],
            "end_x": [90.0, 90.0],
            "end_y": [10.0, 10.0],
        }
    )
    ratings = model.rate(actions)
    assert ratings[0] == pytest.approx(0.2)
    assert np.isnan(ratings[1])
