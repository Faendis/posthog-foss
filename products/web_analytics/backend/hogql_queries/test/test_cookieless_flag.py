from unittest.mock import MagicMock, patch

from parameterized import parameterized

from products.web_analytics.backend.hogql_queries.cookieless_flag import resolve_cookieless_traffic_is_regular_modifier

FEATURE_ENABLED = "posthoganalytics.feature_enabled"


class TestResolveCookielessTrafficIsRegularModifier:
    @parameterized.expand(
        [
            ("flags_on", True),
            ("flags_off", False),
            ("flags_unavailable", None),
        ]
    )
    def test_default_does_not_depend_on_local_flag_state(self, _name, flag_value):
        with patch(FEATURE_ENABLED, return_value=flag_value) as feature_enabled:
            assert resolve_cookieless_traffic_is_regular_modifier(MagicMock(), None) is True

        feature_enabled.assert_not_called()

    @parameterized.expand([("opted in", True), ("opted out", False)])
    def test_an_explicit_team_setting_wins(self, _name, current):
        assert resolve_cookieless_traffic_is_regular_modifier(MagicMock(), current) is current

    def test_self_hosted_uses_the_same_default(self):
        assert resolve_cookieless_traffic_is_regular_modifier(MagicMock(), None) is True
