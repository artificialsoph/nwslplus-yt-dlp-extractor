from yt_dlp.extractor.imggaming import ImgGamingBaseIE


class NWSLPlusIE(ImgGamingBaseIE):
    IE_NAME = "nwslplus"
    _VALID_URL = ImgGamingBaseIE._VALID_URL_TEMPL % r"(?:plus\.)?nwslsoccer\.com"
    _NETRC_MACHINE = "plus.nwslsoccer.com"
    _REALM = "nwsl"
    _TESTS = [{
        "url": "https://plus.nwslsoccer.com/video/935716",
        "only_matching": True,
    }]
