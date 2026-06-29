from sqlalchemy import create_engine


def get_db_connection():

    engine = create_engine(
        "mysql+pymysql://root:admin123@localhost:3306/project_dev"
    )

    return engine