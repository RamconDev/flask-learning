from app import create_app
from config import DevelopmentConfig, TestingConfig

import utils.transport
import utils.session
app = create_app(DevelopmentConfig)

if __name__ == "__main__":
    app.run(debug=True)