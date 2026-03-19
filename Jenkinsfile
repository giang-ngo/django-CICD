 {

    stages {

        stage('Show Log (manual)') {
            when {
                expression { return params.SHOWLOG == true }
            }
            steps {
                sh '''
                echo "===== SERVER INFO ====="
                whoami
                hostname
                pwd

                echo "===== SYSTEM ====="
                uname -a

                echo "===== DOCKER ====="
                docker ps -a || true
                docker images || true

                echo "===== PORT ====="
                ss -tulpn | grep 8000 || true
                '''
            }
        }

        stage('Build') {
            when {
                anyOf {
                    buildingTag()
                    expression { return true }
                }
            }
            steps {
                sh '''
                echo "Building Docker image..."
                docker build -t $IMAGE_NAME .
                '''
            }
        }

        stage('Migrate') {
            when {
                anyOf {
                    buildingTag()
                    expression { return true }
                }
            }
            steps {
                sh '''
                docker run --rm \
                  -e SECRET_KEY=$SECRET_KEY \
                  -e DB_NAME=$DB_NAME \
                  -e DB_USER=$DB_USER \
                  -e DB_PASSWORD=$DB_PASSWORD \
                  -e DB_HOST=$DB_HOST \
                  -e DB_PORT=$DB_PORT \
                  $IMAGE_NAME python manage.py migrate

                docker run --rm \
                  -e SECRET_KEY=$SECRET_KEY \
                  -e DB_NAME=$DB_NAME \
                  -e DB_USER=$DB_USER \
                  -e DB_PASSWORD=$DB_PASSWORD \
                  -e DB_HOST=$DB_HOST \
                  -e DB_PORT=$DB_PORT \
                  $IMAGE_NAME python manage.py collectstatic --noinput
                '''
            }
        }

        stage('Deploy (manual)') {
            when {
                expression { return params.DEPLOY == true }
            }
            steps {
                script {
                    if (env.BUILD_USER_ID == "giang" || env.BUILD_USER_ID == null) {
                        sh '''
                        echo "Stopping old container..."
                        docker stop $CONTAINER_NAME || true
                        docker rm $CONTAINER_NAME || true

                        echo "Running new container..."
                        docker run -d \
                          --name $CONTAINER_NAME \
                          -p 8000:8000 \
                          -e SECRET_KEY=$SECRET_KEY \
                          -e DB_NAME=$DB_NAME \
                          -e DB_USER=$DB_USER \
                          -e DB_PASSWORD=$DB_PASSWORD \
                          -e DB_HOST=$DB_HOST \
                          -e DB_PORT=$DB_PORT \
                          $IMAGE_NAME
                        '''
                    } else {
                        error "Permission denied"
                    }
                }
            }
        }
    }

    parameters {
        booleanParam(name: 'DEPLOY', defaultValue: false, description: 'Run deploy stage')
        booleanParam(name: 'SHOWLOG', defaultValue: false, description: 'Show server logs')
    }
}
