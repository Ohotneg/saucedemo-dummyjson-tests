pipeline {
    agent any

    options {
        timestamps()
    }

    stages {
        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Code Style') {
            steps {
                sh 'docker compose run --build --rm --no-deps tests flake8 .'
            }
        }

        stage('Run tests') {
            steps {
                sh 'docker compose up --build --exit-code-from tests'
            }
        }
    }

    post {
        always {
            script {
                try {
                    sh 'docker compose cp tests:/app/allure-results ./allure-results'

                    allure([
                        includeProperties: false,
                        jdk: '',
                        results: [[path: 'allure-results']]
                    ])
                } finally {
                    sh 'docker compose down --remove-orphans || true'
                }
            }
        }
    }
}