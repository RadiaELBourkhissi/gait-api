from flask import Flask, request, jsonify
import psycopg2

ESP_DB = dict(
    host="localhost",
    database="my_base",
    user="postgres",
    password="postgres"
)

app = Flask(__name__)

@app.route("/sensor_data", methods=["POST"])
def sensor_data():

    data = request.json

    try:

        conn = psycopg2.connect(**ESP_DB)
        cur = conn.cursor()

        for d in data:

            sensor = d.get("sensor")
            timestamp = d.get("timestamp")

            if sensor == "accelerometer" or sensor == "gyroscope":

                x = d.get("x")
                y = d.get("y")
                z = d.get("z")

                cur.execute("""
                    INSERT INTO sensor_data2
                    (sensor_type, x, y, z, timestamp)
                    VALUES (%s,%s,%s,%s,to_timestamp(%s/1000.0))
                """, (sensor, x, y, z, timestamp))


            elif sensor == "gps":

                lat = d.get("latitude")
                lon = d.get("longitude")

                cur.execute("""
                    INSERT INTO sensor_data2
                    (sensor_type, latitude, longitude, timestamp)
                    VALUES (%s,%s,%s,to_timestamp(%s/1000.0))
                """, ("gps", lat, lon, timestamp))


        conn.commit()
        cur.close()
        conn.close()

        return jsonify({"status":"inserted"}),200

    except Exception as e:

        print("ERROR:",e)
        return jsonify({"error":str(e)}),400


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000, debug=True)