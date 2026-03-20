pipeline {
    agent { label 'gitlab-server' }

    environment {
        IMAGE_NAME = "django-app"
        CONTAINER_NAME = "django-app"

       SECRET_KEY="your SECRET_KEY"
        DB_NAME="your DB_NAME"
        DB_USER="your DB_USER"
        DB_PASSWORD= "your DB_PASSWORD"
        DB_HOST="your DB_HOST"
        DB_PORT= "your DB_PORT"
    }

    parameters {
        booleanParam(name: 'DEPLOY', defaultValue: false, description: 'Run deploy stage')
    }

    stages {

        stage('Build') {
            steps {
                sh '''
                echo "Building Docker image..."
                docker build -t $IMAGE_NAME .
                '''
            }
        }

        stage('Deploy (manual)') {
            when {
                expression { return params.DEPLOY == true }
            }
            steps {
                script {
                    try {
                        timeout(time: 5, unit: 'MINUTES') {

                            def userChoice = input(
                                message: "Can it be deployed?",
                                submitter: 'giang',
                                parameters: [
                                    choice(
                                        name: 'DEPLOY_CONFIRM',
                                        choices: ['no', 'yes'],
                                        description: 'Choose "yes" to deploy'
                                    )
                                ]
                            )

                            if (userChoice == 'yes') {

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
                                echo "Deployment cancelled!"
                            }
                        }
                    } catch (err) {
                        echo "Timeout or aborted!"
                    }
                }
            }
        }
    }
}
