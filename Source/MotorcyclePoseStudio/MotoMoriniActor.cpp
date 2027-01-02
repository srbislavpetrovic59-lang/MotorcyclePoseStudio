#include "TimerManager.h"
#include "MotoMoriniChainPath.h"
#include "MotoMoriniActor.h"
#include "Components/SceneComponent.h"
#include "Components/StaticMeshComponent.h"
#include "Components/SpotLightComponent.h"
#include "Materials/MaterialInstanceDynamic.h"
#include "Components/InstancedStaticMeshComponent.h"
#include "Engine/StaticMesh.h"
#include "UObject/ConstructorHelpers.h"

AMotoMoriniActor::AMotoMoriniActor()
{
    PrimaryActorTick.bCanEverTick = false;

    MotorcycleRoot = CreateDefaultSubobject<USceneComponent>(TEXT("MotorcycleRoot"));
    SetRootComponent(MotorcycleRoot);
    MotorcycleRoot->SetMobility(EComponentMobility::Movable);

    Chassis = CreateDefaultSubobject<UStaticMeshComponent>(TEXT("Chassis"));
    Chassis->SetupAttachment(MotorcycleRoot);
    Chassis->SetMobility(EComponentMobility::Movable);
    Chassis->SetCollisionEnabled(ECollisionEnabled::NoCollision);
    Chassis->SetRelativeTransform(FTransform(FQuat(0, -0, 0, 1), FVector(0, 0, 0), FVector(1, 1, 1)));
    static ConstructorHelpers::FObjectFinder<UStaticMesh> Asset_Chassis(TEXT("/Game/MotoMorini/Meshes/SM_MM_Chassis.SM_MM_Chassis"));
    if (Asset_Chassis.Succeeded())
    {
        Chassis->SetStaticMesh(Asset_Chassis.Object);
    }

    static ConstructorHelpers::FObjectFinder<UMaterialInterface> Asset_LicensePlate(
        TEXT("/Game/MotoMorini/Materials/M_MM_LicensePlate_3190.M_MM_LicensePlate_3190"));

    if (Asset_LicensePlate.Succeeded())
    {
        Chassis->SetMaterial(12, Asset_LicensePlate.Object);
    }

    FrontSprocket = CreateDefaultSubobject<UStaticMeshComponent>(TEXT("FrontSprocket"));
    FrontSprocket->SetupAttachment(Chassis);
    FrontSprocket->SetMobility(EComponentMobility::Movable);
    FrontSprocket->SetCollisionEnabled(ECollisionEnabled::NoCollision);
    FrontSprocket->SetRelativeTransform(FTransform(FQuat(0, 0, 0, 1), FVector(64.499998092651367, -9.1999992728233337, 39.599999785423279), FVector(1, 1, 1)));
    static ConstructorHelpers::FObjectFinder<UStaticMesh> Asset_FrontSprocket(TEXT("/Game/MotoMorini/Meshes/SM_MM_FrontSprocket.SM_MM_FrontSprocket"));
    if (Asset_FrontSprocket.Succeeded())
    {
        FrontSprocket->SetStaticMesh(Asset_FrontSprocket.Object);
    }

    GearShiftLever = CreateDefaultSubobject<UStaticMeshComponent>(TEXT("GearShiftLever"));
    GearShiftLever->SetupAttachment(Chassis);
    GearShiftLever->SetMobility(EComponentMobility::Movable);
    GearShiftLever->SetCollisionEnabled(ECollisionEnabled::NoCollision);
    GearShiftLever->SetRelativeTransform(FTransform(FQuat(0, 0, 0, 1), FVector(56.499999761581421, -16.500000655651093, 36.500000953674316), FVector(1, 1, 1)));
    static ConstructorHelpers::FObjectFinder<UStaticMesh> Asset_GearShiftLever(TEXT("/Game/MotoMorini/Meshes/SM_MM_GearShiftLever.SM_MM_GearShiftLever"));
    if (Asset_GearShiftLever.Succeeded())
    {
        GearShiftLever->SetStaticMesh(Asset_GearShiftLever.Object);
    }

    PassengerFootpeg_L = CreateDefaultSubobject<UStaticMeshComponent>(TEXT("PassengerFootpeg_L"));
    PassengerFootpeg_L->SetupAttachment(Chassis);
    PassengerFootpeg_L->SetMobility(EComponentMobility::Movable);
    PassengerFootpeg_L->SetCollisionEnabled(ECollisionEnabled::NoCollision);
    PassengerFootpeg_L->SetRelativeTransform(FTransform(FQuat(0, 0, 0, 1), FVector(30.000001192092896, -25, 49.000000953674316), FVector(1, 1, 1)));
    static ConstructorHelpers::FObjectFinder<UStaticMesh> Asset_PassengerFootpeg_L(TEXT("/Game/MotoMorini/Meshes/SM_MM_PassengerFootpeg_L.SM_MM_PassengerFootpeg_L"));
    if (Asset_PassengerFootpeg_L.Succeeded())
    {
        PassengerFootpeg_L->SetStaticMesh(Asset_PassengerFootpeg_L.Object);
    }

    PassengerFootpeg_R = CreateDefaultSubobject<UStaticMeshComponent>(TEXT("PassengerFootpeg_R"));
    PassengerFootpeg_R->SetupAttachment(Chassis);
    PassengerFootpeg_R->SetMobility(EComponentMobility::Movable);
    PassengerFootpeg_R->SetCollisionEnabled(ECollisionEnabled::NoCollision);
    PassengerFootpeg_R->SetRelativeTransform(FTransform(FQuat(0, 0, 0, 1), FVector(30.000001192092896, 25, 49.000000953674316), FVector(1, 1, 1)));
    static ConstructorHelpers::FObjectFinder<UStaticMesh> Asset_PassengerFootpeg_R(TEXT("/Game/MotoMorini/Meshes/SM_MM_PassengerFootpeg_R.SM_MM_PassengerFootpeg_R"));
    if (Asset_PassengerFootpeg_R.Succeeded())
    {
        PassengerFootpeg_R->SetStaticMesh(Asset_PassengerFootpeg_R.Object);
    }

    RearBrakePedal = CreateDefaultSubobject<UStaticMeshComponent>(TEXT("RearBrakePedal"));
    RearBrakePedal->SetupAttachment(Chassis);
    RearBrakePedal->SetMobility(EComponentMobility::Movable);
    RearBrakePedal->SetCollisionEnabled(ECollisionEnabled::NoCollision);
    RearBrakePedal->SetRelativeTransform(FTransform(FQuat(0, 0, 0, 1), FVector(56.499999761581421, 16.500000655651093, 36.500000953674316), FVector(1, 1, 1)));
    static ConstructorHelpers::FObjectFinder<UStaticMesh> Asset_RearBrakePedal(TEXT("/Game/MotoMorini/Meshes/SM_MM_RearBrakePedal.SM_MM_RearBrakePedal"));
    if (Asset_RearBrakePedal.Succeeded())
    {
        RearBrakePedal->SetStaticMesh(Asset_RearBrakePedal.Object);
    }

    RearIndicator_L = CreateDefaultSubobject<UStaticMeshComponent>(TEXT("RearIndicator_L"));
    RearIndicator_L->SetupAttachment(Chassis);
    RearIndicator_L->SetMobility(EComponentMobility::Movable);
    RearIndicator_L->SetCollisionEnabled(ECollisionEnabled::NoCollision);
    RearIndicator_L->SetRelativeTransform(FTransform(FQuat(0, 0, 0, 1), FVector(-10.200000554323196, -18.000000715255737, 79.000002145767212), FVector(1, 1, 1)));
    static ConstructorHelpers::FObjectFinder<UStaticMesh> Asset_RearIndicator_L(TEXT("/Game/MotoMorini/Meshes/SM_MM_RearIndicator_L.SM_MM_RearIndicator_L"));
    if (Asset_RearIndicator_L.Succeeded())
    {
        RearIndicator_L->SetStaticMesh(Asset_RearIndicator_L.Object);
    }

    RearIndicator_R = CreateDefaultSubobject<UStaticMeshComponent>(TEXT("RearIndicator_R"));
    RearIndicator_R->SetupAttachment(Chassis);
    RearIndicator_R->SetMobility(EComponentMobility::Movable);
    RearIndicator_R->SetCollisionEnabled(ECollisionEnabled::NoCollision);
    RearIndicator_R->SetRelativeTransform(FTransform(FQuat(0, 0, 0, 1), FVector(-10.200000554323196, 18.000000715255737, 79.000002145767212), FVector(1, 1, 1)));
    static ConstructorHelpers::FObjectFinder<UStaticMesh> Asset_RearIndicator_R(TEXT("/Game/MotoMorini/Meshes/SM_MM_RearIndicator_R.SM_MM_RearIndicator_R"));
    if (Asset_RearIndicator_R.Succeeded())
    {
        RearIndicator_R->SetStaticMesh(Asset_RearIndicator_R.Object);
    }

    RearSwingarm = CreateDefaultSubobject<UStaticMeshComponent>(TEXT("RearSwingarm"));
    RearSwingarm->SetupAttachment(Chassis);
    RearSwingarm->SetMobility(EComponentMobility::Movable);
    RearSwingarm->SetCollisionEnabled(ECollisionEnabled::NoCollision);
    RearSwingarm->SetRelativeTransform(FTransform(FQuat(0, 0, 0, 1), FVector(56.999999284744263, 0, 38.999998569488525), FVector(1, 1, 1)));
    static ConstructorHelpers::FObjectFinder<UStaticMesh> Asset_RearSwingarm(TEXT("/Game/MotoMorini/Meshes/SM_MM_RearSwingarm.SM_MM_RearSwingarm"));
    if (Asset_RearSwingarm.Succeeded())
    {
        RearSwingarm->SetStaticMesh(Asset_RearSwingarm.Object);
    }

    SideStand = CreateDefaultSubobject<UStaticMeshComponent>(TEXT("SideStand"));
    SideStand->SetupAttachment(Chassis);
    SideStand->SetMobility(EComponentMobility::Movable);
    SideStand->SetCollisionEnabled(ECollisionEnabled::NoCollision);
    SideStand->SetRelativeTransform(FTransform(FQuat(-0.015991404442425434, 0.47786969126873646, -0.8777938139982242, 0.029374363944298727), FVector(61.000007390975952, -18.499994277954102, 30.499997735023499), FVector(1.0000000751868414, 0.99999978774327913, 1.0000001175263378)));
    static ConstructorHelpers::FObjectFinder<UStaticMesh> Asset_SideStand(TEXT("/Game/MotoMorini/Meshes/SM_MM_SideStand.SM_MM_SideStand"));
    if (Asset_SideStand.Succeeded())
    {
        SideStand->SetStaticMesh(Asset_SideStand.Object);
    }

    SideStandSpring = CreateDefaultSubobject<UStaticMeshComponent>(TEXT("SideStandSpring"));
    SideStandSpring->SetupAttachment(Chassis);
    SideStandSpring->SetMobility(EComponentMobility::Movable);
    SideStandSpring->SetCollisionEnabled(ECollisionEnabled::NoCollision);
    SideStandSpring->SetRelativeTransform(FTransform(FQuat(-0.039972799187793707, -0.82975259206258567, 8.8374617346342887e-09, 0.55669813300433502), FVector(65.000009536743164, -22.500000894069672, 36.500003933906555), FVector(1.0000000714313348, 1.0000000671574714, 0.99999993571735324)));
    static ConstructorHelpers::FObjectFinder<UStaticMesh> Asset_SideStandSpring(TEXT("/Game/MotoMorini/Meshes/SM_MM_SideStandSpring.SM_MM_SideStandSpring"));
    if (Asset_SideStandSpring.Succeeded())
    {
        SideStandSpring->SetStaticMesh(Asset_SideStandSpring.Object);
    }

    Steering = CreateDefaultSubobject<UStaticMeshComponent>(TEXT("Steering"));
    Steering->SetupAttachment(Chassis);
    Steering->SetMobility(EComponentMobility::Movable);
    Steering->SetCollisionEnabled(ECollisionEnabled::NoCollision);
    Steering->SetRelativeTransform(FTransform(FQuat(-3.6324114049965069e-08, -0.21643965014374694, -8.0528635834923062e-09, 0.97629599909333376), FVector(120.56844234466553, 4.7877496411885545e-08, 73.195338249206543), FVector(1.0000000013345165, 1.0000000000000027, 1.0000000013345192)));
    static ConstructorHelpers::FObjectFinder<UStaticMesh> Asset_Steering(TEXT("/Game/MotoMorini/Meshes/SM_MM_Steering.SM_MM_Steering"));
    if (Asset_Steering.Succeeded())
    {
        Steering->SetStaticMesh(Asset_Steering.Object);
    }

    TailLightLens = CreateDefaultSubobject<UStaticMeshComponent>(TEXT("TailLightLens"));
    TailLightLens->SetupAttachment(Chassis);
    TailLightLens->SetMobility(EComponentMobility::Movable);
    TailLightLens->SetCollisionEnabled(ECollisionEnabled::NoCollision);
    TailLightLens->SetRelativeTransform(FTransform(FQuat(0, 0, 0, 1), FVector(-12.5, 0, 80.500006675720215), FVector(1, 1, 1)));
    static ConstructorHelpers::FObjectFinder<UStaticMesh> Asset_TailLightLens(TEXT("/Game/MotoMorini/Meshes/SM_MM_TailLightLens.SM_MM_TailLightLens"));
    if (Asset_TailLightLens.Succeeded())
    {
        TailLightLens->SetStaticMesh(Asset_TailLightLens.Object);
    }

    ClutchLever = CreateDefaultSubobject<UStaticMeshComponent>(TEXT("ClutchLever"));
    ClutchLever->SetupAttachment(Steering);
    ClutchLever->SetMobility(EComponentMobility::Movable);
    ClutchLever->SetCollisionEnabled(ECollisionEnabled::NoCollision);
    ClutchLever->SetRelativeTransform(FTransform(FQuat(3.6324116365043048e-08, 0.21643965014374691, 8.0528576117939729e-09, 0.97629599909333364), FVector(2.3808779257646724, -25.800001669164345, 40.05091977864128), FVector(0.9999999986654835, 0.99999999999999734, 0.99999999866548084)));
    static ConstructorHelpers::FObjectFinder<UStaticMesh> Asset_ClutchLever(TEXT("/Game/MotoMorini/Meshes/SM_MM_ClutchLever.SM_MM_ClutchLever"));
    if (Asset_ClutchLever.Succeeded())
    {
        ClutchLever->SetStaticMesh(Asset_ClutchLever.Object);
    }

    DashboardScreen = CreateDefaultSubobject<UStaticMeshComponent>(TEXT("DashboardScreen"));
    DashboardScreen->SetupAttachment(Steering);
    DashboardScreen->SetMobility(EComponentMobility::Movable);
    DashboardScreen->SetCollisionEnabled(ECollisionEnabled::NoCollision);
    DashboardScreen->SetRelativeTransform(FTransform(FQuat(3.7170637722781528e-08, -0.043619435542108731, -1.6229059521906883e-09, 0.9990482194784126), FVector(9.4249715597155799, -2.3870894829022414e-06, 31.43591431426038), FVector(0.99999994157069616, 0.99999999999999734, 0.9999999415706935)));
    static ConstructorHelpers::FObjectFinder<UStaticMesh> Asset_DashboardScreen(TEXT("/Game/MotoMorini/Meshes/SM_MM_DashboardScreen.SM_MM_DashboardScreen"));
    if (Asset_DashboardScreen.Succeeded())
    {
        DashboardScreen->SetStaticMesh(Asset_DashboardScreen.Object);
    }

    FrontBrakeLever = CreateDefaultSubobject<UStaticMeshComponent>(TEXT("FrontBrakeLever"));
    FrontBrakeLever->SetupAttachment(Steering);
    FrontBrakeLever->SetMobility(EComponentMobility::Movable);
    FrontBrakeLever->SetCollisionEnabled(ECollisionEnabled::NoCollision);
    FrontBrakeLever->SetRelativeTransform(FTransform(FQuat(3.6324116365043048e-08, 0.21643965014374691, 8.0528576117939729e-09, 0.97629599909333364), FVector(2.3808887297950299, 25.799995612863952, 40.050918580301982), FVector(0.9999999986654835, 0.99999999999999734, 0.99999999866548084)));
    static ConstructorHelpers::FObjectFinder<UStaticMesh> Asset_FrontBrakeLever(TEXT("/Game/MotoMorini/Meshes/SM_MM_FrontBrakeLever.SM_MM_FrontBrakeLever"));
    if (Asset_FrontBrakeLever.Succeeded())
    {
        FrontBrakeLever->SetStaticMesh(Asset_FrontBrakeLever.Object);
    }

    FrontIndicator_L = CreateDefaultSubobject<UStaticMeshComponent>(TEXT("FrontIndicator_L"));
    FrontIndicator_L->SetupAttachment(Steering);
    FrontIndicator_L->SetMobility(EComponentMobility::Movable);
    FrontIndicator_L->SetCollisionEnabled(ECollisionEnabled::NoCollision);
    FrontIndicator_L->SetRelativeTransform(FTransform(FQuat(3.6324114049965069e-08, 0.21643965014374694, 8.0528635834923062e-09, 0.97629599909333376), FVector(10.846442017468178, -18.000000276398399, 13.484115978688681), FVector(0.9999999986654835, 0.99999999999999734, 0.99999999866548084)));
    static ConstructorHelpers::FObjectFinder<UStaticMesh> Asset_FrontIndicator_L(TEXT("/Game/MotoMorini/Meshes/SM_MM_FrontIndicator_L.SM_MM_FrontIndicator_L"));
    if (Asset_FrontIndicator_L.Succeeded())
    {
        FrontIndicator_L->SetStaticMesh(Asset_FrontIndicator_L.Object);
    }

    FrontIndicator_R = CreateDefaultSubobject<UStaticMeshComponent>(TEXT("FrontIndicator_R"));
    FrontIndicator_R->SetupAttachment(Steering);
    FrontIndicator_R->SetMobility(EComponentMobility::Movable);
    FrontIndicator_R->SetCollisionEnabled(ECollisionEnabled::NoCollision);
    FrontIndicator_R->SetRelativeTransform(FTransform(FQuat(3.6324114049965069e-08, 0.21643965014374694, 8.0528635834923062e-09, 0.97629599909333376), FVector(10.846442017468181, 18.000001154112873, 13.48411865752411), FVector(0.9999999986654835, 0.99999999999999734, 0.99999999866548084)));
    static ConstructorHelpers::FObjectFinder<UStaticMesh> Asset_FrontIndicator_R(TEXT("/Game/MotoMorini/Meshes/SM_MM_FrontIndicator_R.SM_MM_FrontIndicator_R"));
    if (Asset_FrontIndicator_R.Succeeded())
    {
        FrontIndicator_R->SetStaticMesh(Asset_FrontIndicator_R.Object);
    }

    FrontSuspension = CreateDefaultSubobject<UStaticMeshComponent>(TEXT("FrontSuspension"));
    FrontSuspension->SetupAttachment(Steering);
    FrontSuspension->SetMobility(EComponentMobility::Movable);
    FrontSuspension->SetCollisionEnabled(ECollisionEnabled::NoCollision);
    FrontSuspension->SetRelativeTransform(FTransform(FQuat(4.6861042841370431e-16, -1.3505037797481475e-08, -3.4020074790949824e-16, 0.99999999999999967), FVector(2.1541028839585743, 3.469955081584486e-06, -47.275007398409919), FVector(1.0000000125950081, 1, 1.0000000125950081)));
    static ConstructorHelpers::FObjectFinder<UStaticMesh> Asset_FrontSuspension(TEXT("/Game/MotoMorini/Meshes/SM_MM_FrontSuspension.SM_MM_FrontSuspension"));
    if (Asset_FrontSuspension.Succeeded())
    {
        FrontSuspension->SetStaticMesh(Asset_FrontSuspension.Object);
    }

    HeadlightLens = CreateDefaultSubobject<UStaticMeshComponent>(TEXT("HeadlightLens"));
    HeadlightLens->SetupAttachment(Steering);
    HeadlightLens->SetMobility(EComponentMobility::Movable);
    HeadlightLens->SetCollisionEnabled(ECollisionEnabled::NoCollision);
    HeadlightLens->SetRelativeTransform(FTransform(FQuat(3.6324113955902576e-08, 0.21643963120111154, 8.0528617496426819e-09, 0.9762960032928153), FVector(16.162132994503999, -1.1952289802807441e-06, 15.418883617335029), FVector(0.012000000088293938, 0.083999998867511527, 0.083999998755412225)));
    static ConstructorHelpers::FObjectFinder<UStaticMesh> Asset_HeadlightLens(TEXT("/Game/MotoMorini/Meshes/SM_MM_HeadlightLens.SM_MM_HeadlightLens"));
    if (Asset_HeadlightLens.Succeeded())
    {
        HeadlightLens->SetStaticMesh(Asset_HeadlightLens.Object);
    }

    const FVector BeamLocation =
        HeadlightLens->GetRelativeLocation() +
        HeadlightLens->GetRelativeRotation().RotateVector(
            FVector(1.5, 0.0, 0.0));

    HeadlightLowBeam =
        CreateDefaultSubobject<USpotLightComponent>(
            TEXT("HeadlightLowBeam"));

    HeadlightLowBeam->SetupAttachment(Steering);
    HeadlightLowBeam->SetMobility(EComponentMobility::Movable);
    HeadlightLowBeam->SetRelativeLocation(BeamLocation);
    HeadlightLowBeam->SetRelativeRotation(FRotator(-27.0, 0.0, 0.0));
    HeadlightLowBeam->SetIntensityUnits(ELightUnits::Lumens);
    HeadlightLowBeam->SetIntensity(1200.0f);
    HeadlightLowBeam->SetAttenuationRadius(6000.0f);
    HeadlightLowBeam->SetInnerConeAngle(15.0f);
    HeadlightLowBeam->SetOuterConeAngle(35.0f);
    HeadlightLowBeam->SetUseTemperature(true);
    HeadlightLowBeam->SetTemperature(5500.0f);
    HeadlightLowBeam->SetVisibility(false);

    HeadlightHighBeam =
        CreateDefaultSubobject<USpotLightComponent>(
            TEXT("HeadlightHighBeam"));

    HeadlightHighBeam->SetupAttachment(Steering);
    HeadlightHighBeam->SetMobility(EComponentMobility::Movable);
    HeadlightHighBeam->SetRelativeLocation(BeamLocation);
    HeadlightHighBeam->SetRelativeRotation(FRotator(-25.0, 0.0, 0.0));
    HeadlightHighBeam->SetIntensityUnits(ELightUnits::Lumens);
    HeadlightHighBeam->SetIntensity(2000.0f);
    HeadlightHighBeam->SetAttenuationRadius(15000.0f);
    HeadlightHighBeam->SetInnerConeAngle(8.0f);
    HeadlightHighBeam->SetOuterConeAngle(20.0f);
    HeadlightHighBeam->SetUseTemperature(true);
    HeadlightHighBeam->SetTemperature(5500.0f);
    HeadlightHighBeam->SetVisibility(false);

    LicensePlateLight = CreateDefaultSubobject<USpotLightComponent>(TEXT("LicensePlateLight"));
    LicensePlateLight->SetupAttachment(Chassis);
    LicensePlateLight->SetMobility(EComponentMobility::Movable);
    LicensePlateLight->SetRelativeLocation(FVector(-20.0, 0.0, 78.0));
    LicensePlateLight->SetRelativeRotation(FRotator(-78.0, 0.0, 0.0));
    LicensePlateLight->SetIntensityUnits(ELightUnits::Lumens);
    LicensePlateLight->SetIntensity(0.03f);
    LicensePlateLight->SetAttenuationRadius(25.0f);
    LicensePlateLight->SetInnerConeAngle(25.0f);
    LicensePlateLight->SetOuterConeAngle(55.0f);
    LicensePlateLight->SetUseTemperature(true);
    LicensePlateLight->SetTemperature(5000.0f);
    LicensePlateLight->SetVisibility(false);

    RearWheel = CreateDefaultSubobject<UStaticMeshComponent>(TEXT("RearWheel"));
    RearWheel->SetupAttachment(RearSwingarm);
    RearWheel->SetMobility(EComponentMobility::Movable);
    RearWheel->SetCollisionEnabled(ECollisionEnabled::NoCollision);
    RearWheel->SetRelativeTransform(FTransform(FQuat(0, 0, 0, 1), FVector(-56.999999284744263, 0, -7.8099995851516724), FVector(1, 1, 1)));
    static ConstructorHelpers::FObjectFinder<UStaticMesh> Asset_RearWheel(TEXT("/Game/MotoMorini/Meshes/SM_MM_RearWheel.SM_MM_RearWheel"));
    if (Asset_RearWheel.Succeeded())
    {
        RearWheel->SetStaticMesh(Asset_RearWheel.Object);
    }

    ShockAxis = CreateDefaultSubobject<UStaticMeshComponent>(TEXT("ShockAxis"));
    ShockAxis->SetupAttachment(Chassis);
    ShockAxis->SetMobility(EComponentMobility::Movable);
    ShockAxis->SetCollisionEnabled(ECollisionEnabled::NoCollision);
    ShockAxis->SetRelativeTransform(FTransform(FQuat(-0.3535534611073709, 0.3535534733706322, -0.61237245041691102, 0.61237233247179612), FVector(47.856411337852478, 8.5000030696392059, 56.500011682510376), FVector(1.0000001192093035, 0.99999993384986863, 0.99999983752724697)));
    static ConstructorHelpers::FObjectFinder<UStaticMesh> Asset_ShockAxis(TEXT("/Game/MotoMorini/Meshes/SM_MM_ShockAxis.SM_MM_ShockAxis"));
    if (Asset_ShockAxis.Succeeded())
    {
        ShockAxis->SetStaticMesh(Asset_ShockAxis.Object);
    }

    ShockSpring = CreateDefaultSubobject<UStaticMeshComponent>(TEXT("ShockSpring"));
    ShockSpring->SetupAttachment(Chassis);
    ShockSpring->SetMobility(EComponentMobility::Movable);
    ShockSpring->SetCollisionEnabled(ECollisionEnabled::NoCollision);
    ShockSpring->SetRelativeTransform(FTransform(FQuat(-0.35355349484394694, 0.35355353690953106, -0.61237239698958235, 0.61237232973708478), FVector(47.856402397155762, 8.5000023245811462, 56.500011682510376), FVector(1.0000000000000062, 0.99999984444293466, 0.99999981464062992)));
    static ConstructorHelpers::FObjectFinder<UStaticMesh> Asset_ShockSpring(TEXT("/Game/MotoMorini/Meshes/SM_MM_ShockSpring_3174.SM_MM_ShockSpring_3174"));
    if (Asset_ShockSpring.Succeeded())
    {
        ShockSpring->SetStaticMesh(Asset_ShockSpring.Object);
    }

    ThrottleGrip = CreateDefaultSubobject<UStaticMeshComponent>(TEXT("ThrottleGrip"));
    ThrottleGrip->SetupAttachment(Steering);
    ThrottleGrip->SetMobility(EComponentMobility::Movable);
    ThrottleGrip->SetCollisionEnabled(ECollisionEnabled::NoCollision);
    ThrottleGrip->SetRelativeTransform(FTransform(FQuat(-0.67403382288441094, 0.091158499111882355, 0.2137249925957081, 0.70120621873130851), FVector(-1.8742246044303068, 32.850000066694584, 42.035111423198288), FVector(0.99999991805998389, 1.0000001192092909, 1.0000001019611329)));
    static ConstructorHelpers::FObjectFinder<UStaticMesh> Asset_ThrottleGrip(TEXT("/Game/MotoMorini/Meshes/SM_MM_ThrottleGrip.SM_MM_ThrottleGrip"));
    if (Asset_ThrottleGrip.Succeeded())
    {
        ThrottleGrip->SetStaticMesh(Asset_ThrottleGrip.Object);
    }

    FrontWheel = CreateDefaultSubobject<UStaticMeshComponent>(TEXT("FrontWheel"));
    FrontWheel->SetupAttachment(FrontSuspension);
    FrontWheel->SetMobility(EComponentMobility::Movable);
    FrontWheel->SetCollisionEnabled(ECollisionEnabled::NoCollision);
    FrontWheel->SetRelativeTransform(FTransform(FQuat(3.6324116447132929e-08, 0.2164396487807172, 8.0528585449247967e-09, 0.97629599939551004), FVector(-1.3323031728609812e-05, 2.7086809603243277e-14, -3.6401174393161237e-07), FVector(0.99999998607047602, 0.99999999999999734, 0.99999998607047336)));
    static ConstructorHelpers::FObjectFinder<UStaticMesh> Asset_FrontWheel(TEXT("/Game/MotoMorini/Meshes/SM_MM_FrontWheel.SM_MM_FrontWheel"));
    if (Asset_FrontWheel.Succeeded())
    {
        FrontWheel->SetStaticMesh(Asset_FrontWheel.Object);
    }

    ChainInnerPlate = CreateDefaultSubobject<UInstancedStaticMeshComponent>(TEXT("ChainInnerPlate"));
    ChainInnerPlate->SetupAttachment(MotorcycleRoot);
    ChainInnerPlate->SetMobility(EComponentMobility::Movable);
    ChainInnerPlate->SetCollisionEnabled(ECollisionEnabled::NoCollision);
    static ConstructorHelpers::FObjectFinder<UStaticMesh> Asset_ChainInnerPlate(TEXT("/Game/MotoMorini/Meshes/SM_MM_ChainInnerPlate.SM_MM_ChainInnerPlate"));
    if (Asset_ChainInnerPlate.Succeeded())
    {
        ChainInnerPlate->SetStaticMesh(Asset_ChainInnerPlate.Object);
    }

    ChainOuterPlate = CreateDefaultSubobject<UInstancedStaticMeshComponent>(TEXT("ChainOuterPlate"));
    ChainOuterPlate->SetupAttachment(MotorcycleRoot);
    ChainOuterPlate->SetMobility(EComponentMobility::Movable);
    ChainOuterPlate->SetCollisionEnabled(ECollisionEnabled::NoCollision);
    static ConstructorHelpers::FObjectFinder<UStaticMesh> Asset_ChainOuterPlate(TEXT("/Game/MotoMorini/Meshes/SM_MM_ChainOuterPlate.SM_MM_ChainOuterPlate"));
    if (Asset_ChainOuterPlate.Succeeded())
    {
        ChainOuterPlate->SetStaticMesh(Asset_ChainOuterPlate.Object);
    }

    ChainPin = CreateDefaultSubobject<UInstancedStaticMeshComponent>(TEXT("ChainPin"));
    ChainPin->SetupAttachment(MotorcycleRoot);
    ChainPin->SetMobility(EComponentMobility::Movable);
    ChainPin->SetCollisionEnabled(ECollisionEnabled::NoCollision);
    static ConstructorHelpers::FObjectFinder<UStaticMesh> Asset_ChainPin(TEXT("/Game/MotoMorini/Meshes/SM_MM_ChainPin.SM_MM_ChainPin"));
    if (Asset_ChainPin.Succeeded())
    {
        ChainPin->SetStaticMesh(Asset_ChainPin.Object);
    }

    ChainRoller = CreateDefaultSubobject<UInstancedStaticMeshComponent>(TEXT("ChainRoller"));
    ChainRoller->SetupAttachment(MotorcycleRoot);
    ChainRoller->SetMobility(EComponentMobility::Movable);
    ChainRoller->SetCollisionEnabled(ECollisionEnabled::NoCollision);
    static ConstructorHelpers::FObjectFinder<UStaticMesh> Asset_ChainRoller(TEXT("/Game/MotoMorini/Meshes/SM_MM_ChainRoller.SM_MM_ChainRoller"));
    if (Asset_ChainRoller.Succeeded())
    {
        ChainRoller->SetStaticMesh(Asset_ChainRoller.Object);
    }

    ChainSeal = CreateDefaultSubobject<UInstancedStaticMeshComponent>(TEXT("ChainSeal"));
    ChainSeal->SetupAttachment(MotorcycleRoot);
    ChainSeal->SetMobility(EComponentMobility::Movable);
    ChainSeal->SetCollisionEnabled(ECollisionEnabled::NoCollision);
    static ConstructorHelpers::FObjectFinder<UStaticMesh> Asset_ChainSeal(TEXT("/Game/MotoMorini/Meshes/SM_MM_ChainSeal.SM_MM_ChainSeal"));
    if (Asset_ChainSeal.Succeeded())
    {
        ChainSeal->SetStaticMesh(Asset_ChainSeal.Object);
    }

}


void AMotoMoriniActor::SetSteeringAngle(float AngleDegrees)
{
    if (!Steering || !FMath::IsFinite(AngleDegrees))
    {
        return;
    }

    SteeringAngleDegrees = FMath::Clamp(
        AngleDegrees, -30.0f, 30.0f
    );

    const FQuat NeutralRotation = FQuat(
        -3.6324114049965069e-08,
        -0.21643965014374694,
        -8.0528635834923062e-09,
         0.97629599909333376
    ).GetNormalized();

    const FQuat DeltaRotation(
        FVector::UpVector,
        FMath::DegreesToRadians(
            static_cast<double>(SteeringAngleDegrees)
        )
    );

    Steering->SetRelativeRotation(
        (NeutralRotation * DeltaRotation).GetNormalized()
    );
}

void AMotoMoriniActor::SetFrontWheelAngle(float AngleDegrees)
{
    if (!FrontWheel || !FMath::IsFinite(AngleDegrees))
    {
        return;
    }

    FrontWheelAngleDegrees = AngleDegrees;

    const FQuat NeutralRotation = FQuat(
        3.6324116447132929e-08,
        0.2164396487807172,
        8.0528585449247967e-09,
        0.97629599939551004
    ).GetNormalized();

    const double WrappedAngle =
        FMath::Fmod(static_cast<double>(AngleDegrees), 360.0);

    const FQuat DeltaRotation(
        FVector::RightVector,
        FMath::DegreesToRadians(WrappedAngle)
    );

    FrontWheel->SetRelativeRotation(
        (NeutralRotation * DeltaRotation).GetNormalized()
    );
}


void AMotoMoriniActor::SetRearWheelAngle(float AngleDegrees)
{
    if (!RearWheel || !FrontSprocket ||
        !FMath::IsFinite(AngleDegrees))
    {
        return;
    }

    RearWheelAngleDegrees = AngleDegrees;

    constexpr double FinalDriveRatio = 46.0 / 15.0;

    const double RearAngle =
        FMath::Fmod(static_cast<double>(AngleDegrees), 360.0);

    const double SprocketAngle =
        FMath::Fmod(
            static_cast<double>(AngleDegrees) * FinalDriveRatio,
            360.0
        );

    const FQuat RearRotation(
        FVector::RightVector,
        FMath::DegreesToRadians(RearAngle)
    );

    const FQuat SprocketRotation(
        FVector::RightVector,
        FMath::DegreesToRadians(SprocketAngle)
    );

    RearWheel->SetRelativeRotation(
        RearRotation.GetNormalized()
    );

    FrontSprocket->SetRelativeRotation(
        SprocketRotation.GetNormalized()
    );

    UpdateChain(static_cast<double>(AngleDegrees));
}

void AMotoMoriniActor::OnConstruction(
    const FTransform& Transform)
{
    Super::OnConstruction(Transform);
    UpdateChain(static_cast<double>(RearWheelAngleDegrees));
}


void AMotoMoriniActor::UpdateChain(double RearAngleDegrees)
{
    using namespace MotoMoriniChain;

    if (!ChainInnerPlate || !ChainOuterPlate ||
        !ChainPin || !ChainRoller || !ChainSeal ||
        !FMath::IsFinite(RearAngleDegrees))
    {
        return;
    }

    double Phase = FMath::Fmod(
        -RearAngleDegrees * RearTeeth / 360.0,
        static_cast<double>(LinkCount)
    );

    if (Phase < 0.0)
    {
        Phase += LinkCount;
    }

    const FVector Pivot(56.999999284744263, 0.0, 38.999998569488525);
    const FVector RearCenter0(0.0, -9.1999992728233337, 31.189998984336853);

    const FQuat SwingRotation(
        FVector::RightVector,
        FMath::DegreesToRadians(
            static_cast<double>(RearSwingarmAngleDegrees)));

    const FVector RearDelta =
        Pivot + SwingRotation.RotateVector(RearCenter0 - Pivot)
        - RearCenter0;

    FVector DynamicPins[LinkCount];

    for (int32 I = 0; I < LinkCount; ++I)
    {
        double Weight = 0.0;

        if (I <= 25)
        {
            Weight = 1.0;
        }
        else if (I < 68)
        {
            Weight = (68.0 - I) / 43.0;
        }
        else if (I <= 75)
        {
            Weight = 0.0;
        }
        else
        {
            Weight = (I - 75.0) / 39.0;
        }

        DynamicPins[I] = NeutralPins[I] + Weight * RearDelta;
    }

    FVector Positions[LinkCount];

    for (int32 I = 0; I < LinkCount; ++I)
    {
        const double S = I + Phase;
        const int32 Base = FMath::FloorToInt(S);
        const double Alpha = S - Base;

        Positions[I] = FMath::Lerp(
            DynamicPins[Base % LinkCount],
            DynamicPins[(Base + 1) % LinkCount],
            Alpha
        );
    }

    TArray<FTransform> InnerTransforms;
    TArray<FTransform> OuterTransforms;
    TArray<FTransform> PinTransforms;
    TArray<FTransform> RollerTransforms;
    TArray<FTransform> SealTransforms;

    InnerTransforms.Reserve(LinkCount);
    OuterTransforms.Reserve(LinkCount);
    PinTransforms.Reserve(LinkCount);
    RollerTransforms.Reserve(LinkCount);
    SealTransforms.Reserve(2 * LinkCount);

    for (int32 I = 0; I < LinkCount; ++I)
    {
        const FVector& P = Positions[I];
        const FVector& Q = Positions[(I + 1) % LinkCount];

        PinTransforms.Emplace(
            FQuat::Identity, P, FVector::OneVector
        );

        RollerTransforms.Emplace(
            FQuat::Identity, P, FVector::OneVector
        );

        SealTransforms.Emplace(
            FQuat::Identity,
            P + FVector(0.0, 0.5925, 0.0),
            FVector::OneVector
        );

        SealTransforms.Emplace(
            FQuat::Identity,
            P - FVector(0.0, 0.5925, 0.0),
            FVector::OneVector
        );

        const FVector Mid = (P + Q) * 0.5;
        const FVector D = Q - P;

        const double Angle = FMath::Atan2(-D.Z, D.X);

        const FQuat Rotation(
            FVector::RightVector, Angle
        );

        const bool bInner = (I % 2 == 0);
        const double Offset = bInner ? 0.4175 : 0.7675;

        TArray<FTransform>& Plates =
            bInner ? InnerTransforms : OuterTransforms;

        Plates.Emplace(
            Rotation,
            Mid + FVector(0.0, Offset, 0.0),
            FVector::OneVector
        );

        Plates.Emplace(
            Rotation,
            Mid - FVector(0.0, Offset, 0.0),
            FVector::OneVector
        );
    }

    auto ApplyTransforms = [](
        UInstancedStaticMeshComponent* Component,
        const TArray<FTransform>& Transforms)
    {
        if (Component->GetInstanceCount() != Transforms.Num())
        {
            Component->ClearInstances();

            Component->AddInstances(
                Transforms, false, false, false
            );
        }
        else
        {
            Component->BatchUpdateInstancesTransforms(
                0, Transforms, false, true, true
            );
        }
    };

    ApplyTransforms(ChainInnerPlate, InnerTransforms);
    ApplyTransforms(ChainOuterPlate, OuterTransforms);
    ApplyTransforms(ChainPin, PinTransforms);
    ApplyTransforms(ChainRoller, RollerTransforms);
    ApplyTransforms(ChainSeal, SealTransforms);
}


void AMotoMoriniActor::SetFrontSuspensionCompression(
    float CompressionMm)
{
    if (!FrontSuspension || !FMath::IsFinite(CompressionMm))
    {
        return;
    }

    FrontSuspensionCompressionMm = CompressionMm;

    const FVector NeutralLocation(
        2.1541028839585743,
        3.469955081584486e-06,
        -47.275007398409919
    );

    const double CompressionCm =
        static_cast<double>(CompressionMm) / 10.0;

    FrontSuspension->SetRelativeLocation(
        NeutralLocation + FVector(0.0, 0.0, CompressionCm)
    );
}

void AMotoMoriniActor::SetRearSwingarmAngle(float AngleDegrees)
{
    if (!RearSwingarm || !ShockAxis || !ShockSpring ||
        !FMath::IsFinite(AngleDegrees))
    {
        return;
    }

    // Neutral geometry in chassis coordinates, cm.
    const FVector Pivot(56.999999284744263, 0.0, 38.999998569488525);
    const FVector Lower0(34.0, 8.5, 48.5);
    const FVector Upper(61.7128193, 8.5, 64.5);

    const double AngleRad = FMath::DegreesToRadians(
        static_cast<double>(AngleDegrees));

    const FQuat SwingRotation(FVector::RightVector, AngleRad);

    const FVector Lower =
        Pivot + SwingRotation.RotateVector(Lower0 - Pivot);

    const FVector Direction0 = Upper - Lower0;
    const FVector Direction = Upper - Lower;

    const double Length0 = Direction0.Size();
    const double Length = Direction.Size();

    if (Length <= KINDA_SMALL_NUMBER)
    {
        return;
    }

    const FVector CenterDelta = (Lower - Lower0) * 0.5;
    const double Scale = Length / Length0;

    const double Angle0 = FMath::Atan2(Direction0.X, Direction0.Z);
    const double Angle1 = FMath::Atan2(Direction.X, Direction.Z);

    const FQuat ShockRotation(
        FVector::RightVector, Angle1 - Angle0);

    const auto UpdateShock =
        [&](UStaticMeshComponent* Component,
            const FVector& NeutralLocation,
            const FQuat& NeutralRotation,
            const FVector& NeutralScale)
    {
        Component->SetRelativeLocation(
            NeutralLocation + CenterDelta);

        Component->SetRelativeRotation(
            (ShockRotation * NeutralRotation).GetNormalized());

        Component->SetRelativeScale3D(
            FVector(NeutralScale.X,
                    NeutralScale.Y,
                    NeutralScale.Z * Scale));
    };

    RearSwingarm->SetRelativeRotation(SwingRotation);

    UpdateShock(
        ShockAxis,
        FVector(47.856411337852478,
                8.5000030696392059,
                56.500011682510376),
        FQuat(-0.3535534611073709,
               0.3535534733706322,
              -0.61237245041691102,
               0.61237233247179612),
        FVector(1.0000001192093035,
                0.99999993384986863,
                0.99999983752724697));

    UpdateShock(
        ShockSpring,
        FVector(47.856402397155762,
                8.5000023245811462,
                56.500011682510376),
        FQuat(-0.35355349484394694,
               0.35355353690953106,
              -0.61237239698958235,
               0.61237232973708478),
        FVector(1.0000000000000062,
                0.99999984444293466,
                0.99999981464062992));

    RearSwingarmAngleDegrees = AngleDegrees;
    RearShockCompressionMm =
        static_cast<float>((Length0 - Length) * 10.0);

    UpdateChain(RearWheelAngleDegrees);
}


void AMotoMoriniActor::UpdateWheelAnimation(
    float SpeedCmPerSecond, float DeltaSeconds)
{
    if (!FMath::IsFinite(SpeedCmPerSecond) ||
        !FMath::IsFinite(DeltaSeconds) ||
        DeltaSeconds <= 0.0f ||
        SpeedCmPerSecond <= 0.0f)
    {
        return;
    }

    constexpr double FrontRadiusCm = 31.26;
    constexpr double RearRadiusCm = 31.19;

    const double DistanceCm =
        static_cast<double>(SpeedCmPerSecond) * DeltaSeconds;

    const double FrontDelta =
        FMath::RadiansToDegrees(DistanceCm / FrontRadiusCm);

    const double RearDelta =
        FMath::RadiansToDegrees(DistanceCm / RearRadiusCm);

    SetFrontWheelAngle(
        static_cast<float>(FrontWheelAngleDegrees + FrontDelta));

    SetRearWheelAngle(
        static_cast<float>(RearWheelAngleDegrees + RearDelta));
}


void AMotoMoriniActor::SetClutchProgress(float Progress)
{
    if (!ClutchLever || !FMath::IsFinite(Progress))
        return;

    const FQuat Neutral(
        3.6324116365043048e-08,
        0.21643965014374691,
        8.0528576117939729e-09,
        0.97629599909333364);

    const double Angle =
        -15.0 * FMath::Clamp(Progress, 0.0f, 1.0f);

    const FQuat Delta(
        FVector::UpVector,
        FMath::DegreesToRadians(Angle));

    ClutchLever->SetRelativeRotation(
        (Neutral.GetNormalized() * Delta).GetNormalized());
}

void AMotoMoriniActor::SetThrottleProgress(float Progress)
{
    if (!ThrottleGrip || !FMath::IsFinite(Progress))
        return;

    const FQuat Neutral(
        -0.67403382288441094,
        0.091158499111882355,
        0.2137249925957081,
        0.70120621873130851);

    const double Angle =
        -60.0 * FMath::Clamp(Progress, 0.0f, 1.0f);

    const FQuat Delta(
        FVector::UpVector,
        FMath::DegreesToRadians(Angle));

    ThrottleGrip->SetRelativeRotation(
        (Neutral.GetNormalized() * Delta).GetNormalized());
}

void AMotoMoriniActor::SetFrontBrakeProgress(float Progress)
{
    if (FMath::IsFinite(Progress))
    {
        const bool bActive = Progress >= 0.05f;

        if (bFrontBrakeLightActive != bActive)
        {
            bFrontBrakeLightActive = bActive;
            UpdateTailLight();
        }
    }

    if (!FrontBrakeLever || !FMath::IsFinite(Progress))
        return;

    const FQuat Neutral(
        3.6324116365043048e-08,
        0.21643965014374691,
        8.0528576117939729e-09,
        0.97629599909333364);

    const double Angle =
        15.0 * FMath::Clamp(Progress, 0.0f, 1.0f);

    const FQuat Delta(
        FVector::UpVector,
        FMath::DegreesToRadians(Angle));

    FrontBrakeLever->SetRelativeRotation(
        (Neutral.GetNormalized() * Delta).GetNormalized());
}

void AMotoMoriniActor::SetRearBrakeProgress(float Progress)
{
    if (FMath::IsFinite(Progress))
    {
        const bool bActive = Progress >= 0.05f;

        if (bRearBrakeLightActive != bActive)
        {
            bRearBrakeLightActive = bActive;
            UpdateTailLight();
        }
    }

    if (!RearBrakePedal || !FMath::IsFinite(Progress))
        return;

    const double Angle =
        12.0 * FMath::Clamp(Progress, 0.0f, 1.0f);

    const FQuat Delta(
        FVector::RightVector,
        FMath::DegreesToRadians(Angle));

    RearBrakePedal->SetRelativeRotation(
        Delta.GetNormalized());
}

void AMotoMoriniActor::SetGearShiftProgress(float Progress)
{
    if (!GearShiftLever || !FMath::IsFinite(Progress))
        return;

    const double Angle =
        12.0 * FMath::Clamp(Progress, -1.0f, 1.0f);

    const FQuat Delta(
        FVector::RightVector,
        FMath::DegreesToRadians(Angle));

    GearShiftLever->SetRelativeRotation(
        Delta.GetNormalized());
}


void AMotoMoriniActor::UpdateGearShiftAnimation(
    int32 CurrentGear, float DeltaSeconds)
{
    if (!FMath::IsFinite(DeltaSeconds) ||
        DeltaSeconds <= 0.0f)
    {
        return;
    }

    if (!bGearAnimationInitialized)
    {
        PreviousAnimationGear = CurrentGear;
        bGearAnimationInitialized = true;
        SetGearShiftProgress(0.0f);
        return;
    }

    if (CurrentGear != PreviousAnimationGear)
    {
        const float Direction =
            (PreviousAnimationGear == 0 && CurrentGear == 1) ? 1.0f :
            (PreviousAnimationGear == 1 && CurrentGear == 0) ? -1.0f :
            (CurrentGear > PreviousAnimationGear ? -1.0f : 1.0f);

        PreviousAnimationGear = CurrentGear;
        GearAnimationTimeRemaining = 0.15f;

        SetGearShiftProgress(Direction);
        return;
    }

    if (GearAnimationTimeRemaining > 0.0f)
    {
        GearAnimationTimeRemaining = FMath::Max(
            0.0f, GearAnimationTimeRemaining - DeltaSeconds);

        if (GearAnimationTimeRemaining <= 0.0f)
        {
            SetGearShiftProgress(0.0f);
        }
    }
}


void AMotoMoriniActor::SetHeadlightMode(int32 Mode)
{
    HeadlightMode = FMath::Clamp(Mode, 0, 2);

    HeadlightLowBeam->SetVisibility(HeadlightMode == 1);
    HeadlightHighBeam->SetVisibility(HeadlightMode == 2);

    LicensePlateLight->SetVisibility(HeadlightMode > 0);

    UpdateTailLight();

    UMaterialInstanceDynamic* LensMaterial =
        Cast<UMaterialInstanceDynamic>(HeadlightLens->GetMaterial(0));

    if (!LensMaterial)
    {
        LensMaterial = HeadlightLens->CreateDynamicMaterialInstance(0);
    }

    if (LensMaterial)
    {
        const float Strength =
            HeadlightMode == 2 ? 15.0f :
            HeadlightMode == 1 ? 5.0f : 0.0f;

        LensMaterial->SetVectorParameterValue(
            TEXT("EmissiveColor"), FLinearColor::White);

        LensMaterial->SetScalarParameterValue(
            TEXT("EmissiveStrength"), Strength);
    }
}


namespace
{
    void ApplyLightEmissive(
        UStaticMeshComponent* Component,
        const FLinearColor& Color,
        float Strength)
    {
        if (!Component)
            return;

        UMaterialInstanceDynamic* MID =
            Cast<UMaterialInstanceDynamic>(
                Component->GetMaterial(0));

        if (!MID)
        {
            MID = Component->CreateDynamicMaterialInstance(0);
        }

        if (MID)
        {
            MID->SetVectorParameterValue(
                TEXT("EmissiveColor"), Color);

            MID->SetScalarParameterValue(
                TEXT("EmissiveStrength"), Strength);
        }
    }
}

void AMotoMoriniActor::UpdateTailLight()
{
    const bool bBraking =
        bFrontBrakeLightActive || bRearBrakeLightActive;

    const float Strength =
        bBraking ? 12.0f :
        HeadlightMode > 0 ? 2.0f : 0.0f;

    ApplyLightEmissive(
        TailLightLens,
        FLinearColor(1.0f, 0.0f, 0.0f),
        Strength);
}

void AMotoMoriniActor::UpdateIndicators()
{
    const bool bLeft =
        bIndicatorPhase &&
        (IndicatorMode == 1 || IndicatorMode == 3);

    const bool bRight =
        bIndicatorPhase &&
        (IndicatorMode == 2 || IndicatorMode == 3);

    const FLinearColor Amber(1.0f, 0.25f, 0.0f);

    ApplyLightEmissive(
        FrontIndicator_L, Amber, bLeft ? 8.0f : 0.0f);

    ApplyLightEmissive(
        RearIndicator_L, Amber, bLeft ? 8.0f : 0.0f);

    ApplyLightEmissive(
        FrontIndicator_R, Amber, bRight ? 8.0f : 0.0f);

    ApplyLightEmissive(
        RearIndicator_R, Amber, bRight ? 8.0f : 0.0f);
}

void AMotoMoriniActor::ToggleIndicatorPhase()
{
    bIndicatorPhase = !bIndicatorPhase;
    UpdateIndicators();
}

void AMotoMoriniActor::SetIndicatorMode(int32 Mode)
{
    IndicatorMode = FMath::Clamp(Mode, 0, 3);

    GetWorldTimerManager().ClearTimer(IndicatorTimerHandle);

    bIndicatorPhase = IndicatorMode != 0;

    UpdateIndicators();

    if (IndicatorMode != 0)
    {
        GetWorldTimerManager().SetTimer(
            IndicatorTimerHandle,
            this,
            &AMotoMoriniActor::ToggleIndicatorPhase,
            1.0f / 3.0f,
            true);
    }
}


void AMotoMoriniActor::BeginPlay()
{
    Super::BeginPlay();

    bFrontBrakeLightActive = false;
    bRearBrakeLightActive = false;

    SetHeadlightMode(0);
    SetIndicatorMode(0);
}


void AMotoMoriniActor::UpdateEngineSimulation(
    float SpeedCmPerSecond,
    int32 CurrentGear,
    float ThrottleProgress,
    float ClutchProgress,
    float DeltaSeconds)
{
    if (!FMath::IsFinite(SpeedCmPerSecond) ||
        !FMath::IsFinite(ThrottleProgress) ||
        !FMath::IsFinite(ClutchProgress) ||
        !FMath::IsFinite(DeltaSeconds) ||
        DeltaSeconds <= 0.0f)
    {
        return;
    }

    constexpr float IdleRPM = 1500.0f;
    constexpr float FreeRevLimitRPM = 9000.0f;
    constexpr float RearRadiusCm = 31.19f;
    constexpr float PrimaryRatio = 2.095f;
    constexpr float FinalRatio = 46.0f / 15.0f;

    // Provisional gearbox ratios based on CF650.
    constexpr float GearRatios[6] = {
        2.353f, 1.714f, 1.333f,
        1.111f, 0.966f, 0.852f
    };

    const float Throttle =
        FMath::Clamp(ThrottleProgress, 0.0f, 1.0f);

    EngineThrottle = Throttle;

    const float Clutch =
        FMath::Clamp(ClutchProgress, 0.0f, 1.0f);

    const float Speed =
        FMath::Max(0.0f, SpeedCmPerSecond);

    const bool bInGear =
        CurrentGear >= 1 && CurrentGear <= 6;

    TransmissionRPM = 0.0f;

    if (bInGear)
    {
        const float WheelRPM =
            60.0f * Speed / (2.0f * PI * RearRadiusCm);

        TransmissionRPM =
            WheelRPM * PrimaryRatio *
            GearRatios[CurrentGear - 1] * FinalRatio;
    }

    const float FreeRPM =
        FMath::Lerp(IdleRPM, FreeRevLimitRPM, Throttle);

    const float Coupling =
        bInGear
            ? FMath::GetMappedRangeValueClamped(
                FVector2D(0.333, 0.733),
                FVector2D(1.0, 0.0),
                static_cast<double>(Clutch))
            : 0.0f;

    const float CoupledRPM =
        FMath::Max(IdleRPM, TransmissionRPM);

    const float TargetRPM =
        FMath::Lerp(FreeRPM, CoupledRPM, Coupling);

    const float ResponseRate =
        TargetRPM > EngineRPM ? 4.0f : 3.0f;

    const float Alpha =
        1.0f - FMath::Exp(-ResponseRate * DeltaSeconds);

    EngineRPM =
        FMath::Lerp(EngineRPM, TargetRPM, Alpha);
}

float AMotoMoriniActor::GetFullThrottleTorqueNm() const
{
    // Estimated full-throttle torque curve.
    // Factory peak torque: 54 Nm at 7000 RPM.
    // Factory peak power: 44.5 kW at 8250 RPM.

    constexpr int32 Count = 10;

    constexpr float RPM[Count] = {
        1500.0f,
        2000.0f,
        3000.0f,
        4000.0f,
        5000.0f,
        6000.0f,
        7000.0f,
        8000.0f,
        8250.0f,
        9000.0f
    };

    constexpr float Torque[Count] = {
        27.0f,
        32.0f,
        40.0f,
        45.0f,
        49.0f,
        52.0f,
        54.0f,
        52.5f,
        51.51f,
        44.0f
    };

    if (!FMath::IsFinite(EngineRPM))
    {
        return 0.0f;
    }

    if (EngineRPM > RPM[Count - 1])
    {
        return 0.0f;
    }

    const float N =
        FMath::Clamp(EngineRPM, RPM[0], RPM[Count - 1]);

    for (int32 I = 0; I < Count - 1; ++I)
    {
        if (N <= RPM[I + 1])
        {
            const float Alpha =
                (N - RPM[I]) / (RPM[I + 1] - RPM[I]);

            return FMath::Lerp(
                Torque[I],
                Torque[I + 1],
                Alpha);
        }
    }

    return Torque[Count - 1];
}


float AMotoMoriniActor::GetEngineTorqueNm() const
{
    return GetFullThrottleTorqueNm() *
        FMath::Clamp(EngineThrottle, 0.0f, 1.0f);
}


float AMotoMoriniActor::GetEnginePowerKW() const
{
    if (!FMath::IsFinite(EngineRPM))
    {
        return 0.0f;
    }

    return GetEngineTorqueNm() *
        EngineRPM * (2.0f * PI / 60000.0f);
}
