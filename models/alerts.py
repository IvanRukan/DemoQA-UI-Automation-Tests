from dataclasses import dataclass

@dataclass
class AlertsData:
    alert_button_text: str
    confirm_alert_text: str
    confirm_result_text: str
    prompt_alert_text: str
    prompt_result_prefix: str

