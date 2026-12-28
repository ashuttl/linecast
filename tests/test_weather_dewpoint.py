"""The dew point overlay flag and runtime setting."""

from linecast._runtime import WeatherRuntime
from linecast._parsers import weather_parser


def _runtime(argv=(), environ=None):
    namespace = weather_parser().parse_args(["--print", *argv])
    return WeatherRuntime.from_sources(namespace, environ=environ or {})


class TestDewpointFlag:
    def test_off_by_default(self):
        assert _runtime().dewpoint is False

    def test_flag_turns_it_on(self):
        assert _runtime(["--dewpoint"]).dewpoint is True

    def test_env_turns_it_on(self):
        assert _runtime(environ={"LINECAST_DEWPOINT": "1"}).dewpoint is True
