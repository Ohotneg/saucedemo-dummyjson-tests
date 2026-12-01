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