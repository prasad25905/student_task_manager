import mysql.connector
def get_database_connection():
        connection = mysql.connector.connect(
            host="gateway01.ap-southeast-1.prod.aws.tidbcloud.com",
            user="28GYHf15Pjk116f.root",
            password="iq0AXEBltBoukGLi",
            database="student_task_manager",
            port=4000
        )
        return connection
